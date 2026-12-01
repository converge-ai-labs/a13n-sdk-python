import asyncio
import json

import httpx
import pytest

from a13n import Client
from a13n.events import TextMessageContent, UnknownEvent
from tests.test_interaction import entry_view, run_view, submitted


def sse(event: str, payload: dict, cursor: str | None = None) -> bytes:
    identifier = f"id: {cursor}\n" if cursor is not None else ""
    return f"{identifier}event: {event}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n".encode()


def delta(event, sequence=1, run="run_1"):
    return sse(
        "delta", {"run_id": run, "sequence": sequence, "attempt": 1, "item": None, "event": event}, f"{sequence}-0"
    )


def test_run_stream_root_preview_authoritative_result_and_no_remote_cancel():
    async def scenario():
        requests = []
        data = delta({"type": "TEXT_MESSAGE_START", "messageId": "root", "role": "assistant"})
        data += delta({"type": "TEXT_MESSAGE_CONTENT", "messageId": "root", "delta": "wrong-run"}, 2, "run_other")
        data += delta(
            {"type": "TEXT_MESSAGE_CONTENT", "messageId": "root", "delta": "child", "subagentRunId": "child"}, 3
        )
        data += delta({"type": "TEXT_MESSAGE_CONTENT", "messageId": "root", "delta": "Hello 🐍"}, 4)
        data += delta(
            {"type": "TEXT_MESSAGE_CONTENT", "messageId": "root", "delta": "hidden", "metadata": {"display": False}}, 5
        )
        data += delta({"type": "FUTURE_KIND"}, 6)

        def handle(req):
            requests.append((req.method, req.url.path))
            if req.method == "POST":
                return httpx.Response(201, json=submitted())
            if req.url.path.endswith("/stream"):
                return httpx.Response(200, content=data, headers={"Content-Type": "text/event-stream"})
            if "/inbox/" in req.url.path:
                return httpx.Response(200, json={**entry_view(status="consumed"), "assigned_run_id": "run_1"})
            return httpx.Response(200, json={**run_view(status="completed"), "output": "Hello 🐍"})

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            async with client.agents("agt").stream("start") as stream:
                assert [text async for text in stream.text_stream] == ["Hello 🐍"]
            assert (await stream.result()).text == "Hello 🐍"
            async with client.runs("run_1").stream() as stream:
                events = [event async for event in stream]
                assert any(isinstance(event, TextMessageContent) for event in events)
                assert any(isinstance(event, UnknownEvent) for event in events)
            assert [path for method, path in requests if method == "POST"] == ["/api/v1/threads"]

    asyncio.run(scenario())


def test_stream_open_deadline_does_not_wait_forever_for_headers():
    from a13n import APITimeoutError

    async def scenario():
        async def handle(_request):
            await asyncio.Event().wait()

        async with Client.public(
            "https://service.example", timeout=0.01, transport=httpx.MockTransport(handle)
        ) as client:
            async with asyncio.timeout(0.5):
                with pytest.raises(APITimeoutError, match="establish"):
                    async with client.sessions("ses_1").stream():
                        pytest.fail("expected the unactioned stream handshake to time out")

    asyncio.run(scenario())
