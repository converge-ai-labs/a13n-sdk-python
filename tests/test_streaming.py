import asyncio
import json

import httpx
import pytest

from a13n import Client, UnexpectedResponseError
from a13n.events import TextMessageContent, UnknownEvent
from tests.test_interaction import entry_view, run_view, submitted
from tests.test_run_items import display_item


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


def test_pending_entry_buffers_live_frames_before_seal_without_binding_a_provisional_run():
    async def scenario():
        early_output = asyncio.Event()
        allow_consumption = asyncio.Event()
        polling = asyncio.Event()
        feed_opened = False
        sealed = False
        closed = False
        inbox_reads = 0

        class LiveFeed(httpx.AsyncByteStream):
            async def __aiter__(self):
                nonlocal sealed
                for number, (run, kind, fields) in enumerate(
                    [
                        ("run_other", "START", {"role": "assistant"}),
                        ("run_other", "CONTENT", {"delta": "wrong run"}),
                        ("run_1", "START", {"role": "assistant"}),
                        ("run_1", "CONTENT", {"delta": "Fast "}),
                        ("run_1", "CONTENT", {"delta": "run"}),
                    ],
                    1,
                ):
                    yield delta({"type": f"TEXT_MESSAGE_{kind}", "messageId": "same-id", **fields}, number, run)
                sealed = True
                early_output.set()

            async def aclose(self):
                nonlocal closed
                closed = True

        async def handle(request):
            nonlocal feed_opened, inbox_reads
            path = request.url.path
            if request.method == "POST":
                assert path == "/api/v1/threads"
                return httpx.Response(201, json=submitted())
            if path.endswith("/stream"):
                assert not sealed and inbox_reads == 0
                feed_opened = True
                return httpx.Response(200, stream=LiveFeed(), headers={"Content-Type": "text/event-stream"})
            if "/inbox/" in path:
                assert feed_opened
                inbox_reads += 1
                if inbox_reads == 1:
                    return httpx.Response(200, json={**entry_view(status="queued"), "assigned_run_id": "run_other"})
                polling.set()
                await allow_consumption.wait()
                return httpx.Response(200, json={**entry_view(status="consumed"), "assigned_run_id": "run_1"})
            assert path.endswith("/runs/run_1") and sealed and allow_consumption.is_set()
            return httpx.Response(200, json={**run_view(status="completed"), "output": "Fast run"})

        async with (
            asyncio.timeout(2),
            Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client,
            client.agents("agt").stream("start", poll_interval=0) as stream,
        ):
            assert feed_opened and inbox_reads == 0

            async def collect():
                return [text async for text in stream.text_stream]

            async with asyncio.TaskGroup() as tasks:
                preview = tasks.create_task(collect())
                await polling.wait()
                await early_output.wait()
                assert sealed and not preview.done()
                allow_consumption.set()
            assert preview.result() == ["Fast ", "run"]
            assert (await stream.result()).text == "Fast run"
        assert closed

    asyncio.run(scenario())


def test_context_closes_early_thread_connection_without_observing_or_cancelling_run():
    async def scenario():
        closed = False

        class IdleFeed(httpx.AsyncByteStream):
            async def __aiter__(self):
                pytest.fail("The idle stream was unexpectedly consumed")
                yield b""

            async def aclose(self):
                nonlocal closed
                closed = True

        def handle(request):
            if request.method == "POST":
                assert request.url.path == "/api/v1/threads"
                return httpx.Response(201, json=submitted())
            assert request.url.path.endswith("/stream")
            return httpx.Response(200, stream=IdleFeed(), headers={"Content-Type": "text/event-stream"})

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            async with client.agents("agt").stream("start"):
                assert not closed
            assert closed

    asyncio.run(scenario())


def test_thread_delta_exposes_typed_item_patch():
    from a13n import types

    async def scenario():
        patch = {"changes": [{"op": "update", "id": "itm_1", "fields": {"state": "waiting"}}]}
        frame = {"run_id": "run_1", "attempt": 1, "sequence": 10, "event": {"type": "FUTURE_KIND"}, "item": patch}
        transport = httpx.MockTransport(
            lambda _: httpx.Response(
                200,
                headers={"Content-Type": "text/event-stream"},
                content=sse("delta", frame, "1-0"),
            )
        )
        async with Client.public("https://service.example", transport=transport) as client:
            async with client.threads("thr_1").stream() as stream:
                result = await anext(stream)
        assert isinstance(result.item, types.ItemPatch) and result.item.to_dict() == patch

    asyncio.run(scenario())


@pytest.mark.parametrize("op", ["create", "future"])
def test_thread_delta_accepts_additions_but_validates_item_change_discriminator(op):
    from a13n import types

    async def scenario():
        item = {**display_item(1, "deferred"), "future_field": 1}
        patch = {"changes": [{"op": op, "item": item}]}
        frame = {"run_id": "run_1", "attempt": 1, "sequence": 10, "event": {"type": "FUTURE_KIND"}, "item": patch}
        transport = httpx.MockTransport(
            lambda _: httpx.Response(
                200, headers={"Content-Type": "text/event-stream"}, content=sse("delta", frame, "1-0")
            )
        )
        async with Client.public("https://service.example", transport=transport) as client:
            async with client.threads("thr_1").stream() as stream:
                if op != "create":
                    with pytest.raises(UnexpectedResponseError, match="Malformed thread stream frame: delta"):
                        await anext(stream)
                    return
                result = await anext(stream)
        assert result.data["item"] == patch
        assert result.item is not None
        change = result.item.changes[0]
        assert isinstance(change, types.ItemCreation)
        assert change.item.state.value == "deferred"
        assert "future_field" not in change.item.to_dict()

    asyncio.run(scenario())
