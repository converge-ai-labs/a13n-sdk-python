import asyncio
import json
from pathlib import Path

import httpx
import pytest

from a13n import Client, UnexpectedResponseError
from a13n.events import ObservationGap, TextCitationsEvent, UnknownEvent
from a13n.session_streaming import (
    SessionDeltaFrame,
    SessionGapFrame,
    SessionItemsFrame,
    SessionOccurrenceFrame,
    SessionSnapshotReset,
    SessionThreadFrame,
)
from tests.test_interaction import entry_view, run_view, thread_view
from tests.test_run_items import display_item
from tests.test_streaming import sse


def session_state() -> dict:
    return {"thread": thread_view(), "current_run": run_view(), "last_run": None, "entries": [entry_view()]}


def session_items() -> dict:
    return {
        "thread_id": "thr_1",
        "run_id": "run_1",
        "first": 1,
        "items": [display_item(1)],
        "complete": False,
    }


def session_delta() -> dict:
    return {
        "thread_id": "thr_1",
        "run_id": "run_1",
        "attempt": 1,
        "sequence": 6,
        "event": {"type": "future-agui-event", "raw": [None, False, 0, {"nested": "value"}]},
        "item": {"changes": [{"op": "create", "item": display_item(1, "waiting")}]},
    }


def read_fixture(name):
    return json.loads((Path(__file__).parent / "fixtures" / f"{name}.json").read_bytes())


def test_all_eight_session_frames_are_typed_and_reconnect_resets_snapshot():
    async def scenario():
        seen = []
        payloads = {
            "thread": session_state(),
            "items": session_items(),
            "delta": session_delta(),
            "gap": {"thread_id": "thr_1", "run_id": "run_1"},
            "app_ready": {"thread_id": "thr_1", "run_id": "run_1", "apps": []},
            "interactions": {"thread_id": "thr_1", "requests": []},
            "schedule": read_fixture("ScheduleEvent"),
            "occurrence": read_fixture("OccurrenceEvent"),
        }
        data = b": heartbeat\r\n\r\n" + b"event: future\ndata: not-json\nid: ignored\n\n"
        data += b"".join(sse(event, value) for event, value in payloads.items())

        def handle(req):
            seen.append(req)
            return httpx.Response(
                200, headers={"Content-Type": "text/event-stream", "X-Request-ID": "req_1"}, content=data
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            async with client.sessions("ses_1").stream() as stream:
                frames = [frame async for frame in stream]
                assert stream.response.request_id == "req_1"
            assert list(payloads) == [frame.event_type for frame in frames]
            assert isinstance(frames[1], SessionItemsFrame)
            assert isinstance(frames[2], SessionDeltaFrame) and isinstance(frames[2].event, UnknownEvent)
            assert frames[2].event.raw == payloads["delta"]["event"]
            assert frames[2].data.item is not None
            assert frames[2].data.item.to_dict() == payloads["delta"]["item"]
            assert frames[-1].data.to_dict() == payloads["occurrence"]
            async with stream.reconnect() as fresh:
                assert isinstance(await anext(fresh), SessionSnapshotReset)
                assert (await anext(fresh)).event_type == "thread"
            assert len(seen) == 2 and all("Last-Event-ID" not in req.headers and not req.url.params for req in seen)

    asyncio.run(scenario())


def test_session_accepts_additive_occurrence_fields_and_enum_values():
    async def scenario():
        payload = read_fixture("OccurrenceEvent")
        payload["occurrence"].update(status="deferred", trigger="future", future_field=1)
        data = sse("occurrence", payload) + sse("gap", {"thread_id": "thr_1", "run_id": "run_1"})
        async with Client.public(
            "https://service.example",
            transport=httpx.MockTransport(
                lambda _: httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=data),
            ),
        ) as client:
            async with client.sessions("ses").stream() as stream:
                occurrence, gap = [frame async for frame in stream]
            assert isinstance(occurrence, SessionOccurrenceFrame)
            assert occurrence.data.occurrence.status.value == "deferred"
            assert occurrence.data.occurrence.trigger.value == "future"
            del payload["occurrence"]["future_field"]
            assert occurrence.data.to_dict() == payload
            assert isinstance(gap, SessionGapFrame) and gap.data.run_id == "run_1"

    asyncio.run(scenario())


def test_session_thread_snapshot_preserves_additive_usage_limits() -> None:
    async def scenario() -> None:
        payload = session_state()
        limits = {"request_limit": 6, "future_limit": {"value": 2}}
        payload["current_run"]["options"] = {
            "overrides": {
                "subagents": {
                    "named": {"worker": {"agent_id": "agt_0123456789abcdef0123", "usage_limits": limits}},
                },
            },
        }
        response = httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=sse("thread", payload))
        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(lambda _: response)
        ) as client:
            async with client.sessions("ses").stream() as stream:
                frame = await anext(stream)
                assert isinstance(frame, SessionThreadFrame)
                run = frame.data.to_dict()["current_run"]
                assert run["options"]["overrides"]["subagents"]["named"]["worker"]["usage_limits"] == limits

    asyncio.run(scenario())


@pytest.mark.parametrize(
    "fields,missing_field",
    [
        pytest.param({}, "status", id="missing-status"),
        pytest.param({"status": ""}, "status", id="empty-status"),
        pytest.param({"status": 123}, "status", id="integer-status"),
        pytest.param({}, "id", id="missing-occurrence-id"),
    ],
)
def test_session_rejects_malformed_occurrence(fields, missing_field):
    async def scenario():
        payload = read_fixture("OccurrenceEvent")
        payload["occurrence"].pop(missing_field)
        payload["occurrence"].update(fields)
        response = httpx.Response(
            200, headers={"Content-Type": "text/event-stream"}, content=sse("occurrence", payload)
        )
        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(lambda _: response)
        ) as client:
            async with client.sessions("ses").stream() as stream:
                with pytest.raises(UnexpectedResponseError, match="Malformed session stream frame: occurrence"):
                    await anext(stream)
        assert response.is_closed

    asyncio.run(scenario())


def test_session_reassembles_interleaved_unicode_citation_fragments_and_types_saved_items():
    async def scenario():
        citation = {"sources": [{"kind": "web", "url": "https://citation.example/", "title": "Café"}]}
        original = {
            "type": "CUSTOM",
            "name": "a13n.text_citations",
            "value": {
                "event": {"message_id": "m1", "citations": [citation], "replace": True},
            },
        }
        raw = json.dumps(original, ensure_ascii=False)

        def fragment(i):
            mid = len(raw) // 2
            return sse(
                "delta",
                {
                    **session_delta(),
                    "sequence": i + 8,
                    "event": {
                        "type": "CUSTOM",
                        "name": "a13n.stream.fragment",
                        "value": {
                            "event": {"id": "f1", "index": i, "count": 2, "data": raw[:mid] if i == 0 else raw[mid:]},
                        },
                    },
                },
            )

        items = session_items()
        items["items"][0]["kind"] = "text_message"
        items["items"][0]["content"] = {"role": "assistant", "text": "Hello", "citations": [citation]}
        data = sse("items", items) + fragment(0) + sse("delta", session_delta()) + fragment(1)
        async with Client.public(
            "https://service.example",
            transport=httpx.MockTransport(
                lambda _: httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=data),
            ),
        ) as client:
            async with client.sessions("ses").stream() as stream:
                saved, unknown, reconstructed = [frame async for frame in stream]
            assert saved.text_messages[0].citations[0].sources[0].url == "https://citation.example/"
            assert isinstance(unknown.event, UnknownEvent)
            assert isinstance(reconstructed.event, TextCitationsEvent)
            assert reconstructed.event.replace and reconstructed.event.message_id == "m1"
            assert reconstructed.event.citations[0].sources[0].title == "Café"

    asyncio.run(scenario())


@pytest.mark.parametrize("data", [b"event: gap\ndata: {}\n\n", b"event: gap\n", b"\xff\n\n"])
def test_malformed_session_frame_releases_connection(data):
    async def scenario():
        response = httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=data)
        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(lambda _: response)
        ) as client:
            with pytest.raises(UnexpectedResponseError):
                async with client.sessions("ses").stream() as stream:
                    await anext(stream)
        assert response.is_closed

    asyncio.run(scenario())


def test_missing_fragment_is_an_observation_gap():
    async def scenario():
        event = {
            "type": "CUSTOM",
            "name": "a13n.stream.fragment",
            "value": {
                "event": {"id": "f1", "index": 0, "count": 2, "data": "{"},
            },
        }
        data = sse("delta", {**session_delta(), "event": event})
        async with Client.public(
            "https://service.example",
            transport=httpx.MockTransport(
                lambda _: httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=data),
            ),
        ) as client:
            async with client.sessions("ses").stream() as stream:
                assert [frame async for frame in stream] == [ObservationGap("incomplete_fragments")]

    asyncio.run(scenario())
