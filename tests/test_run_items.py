import asyncio

import httpx
import pytest

from a13n import APIStatusError, Client
from a13n.generated import models as wire
from tests.test_interaction import NOW, run_view


def display_item(ordinal: int, state: str = "completed") -> dict:
    return {
        "id": f"itm_{ordinal}",
        "ordinal": ordinal,
        "kind": "text_message",
        "state": state,
        "content": {"text": "Saved", "subagentRunId": "child"},
        "started_at": NOW.replace("Z", "+00:00"),
        "first_stream_id": "1-1",
        "last_stream_id": "1-5",
    }


def test_run_snapshot_contains_waiting_item_without_continuation() -> None:
    from attrs import fields

    value = {
        "thread_id": "thr_1",
        "run_id": "run_1",
        "first": 1,
        "items": [display_item(1, "waiting")],
        "complete": False,
    }
    snapshot = wire.RunSnapshot.from_dict(value)
    assert snapshot.items[0].state == wire.ItemState.WAITING
    assert snapshot.to_dict() == value
    assert "continuation" not in {field.name for field in fields(wire.RunSnapshot)}


def test_item_requires_ordinal() -> None:
    value = display_item(1)
    del value["ordinal"]
    with pytest.raises(KeyError):
        wire.Item.from_dict(value)


@pytest.mark.parametrize("status", ["running", "completed"])
def test_recent_tail_above_limit_and_historical_windows_are_native_single_requests(status: str) -> None:
    async def scenario() -> None:
        queries: list[dict[str, str]] = []

        def handle(request: httpx.Request) -> httpx.Response:
            assert request.method == "GET" and request.url.path == "/api/v1/runs/run_1/items"
            query = dict(request.url.params)
            queries.append(query)
            if "before" in query:
                ordinals = [3, 4]
            elif "after" in query:
                ordinals = [1, 2]
            else:
                ordinals = [5, 6, 7]  # All mutable tail retained despite limit=1.
            return httpx.Response(
                200,
                json={
                    "run": run_view(status=status),
                    "items": [
                        display_item(i, state="in_progress" if status == "running" else "completed") for i in ordinals
                    ],
                    "complete": status == "completed",
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            items = client.runs("run_1").items
            baseline = await items.get(limit=1)
            assert baseline.complete == (status == "completed") and len(baseline.items) == 3
            assert baseline.items[0].ordinal == 5  # Even sealed does not mean all history loaded.
            assert baseline.items[0].state == ("in_progress" if status == "running" else "completed")
            assert baseline.items[0].content.to_dict()["subagentRunId"] == "child"
            for page in [(await items.get(before=5, limit=2)), (await items.get(after=0, limit=2))]:
                assert page.complete == (status == "completed")
            await items.get()
            await items.get(before=None, after=None)
        assert queries == [{"limit": "1"}, {"before": "5", "limit": "2"}, {"after": "0", "limit": "2"}, {}, {}]

    asyncio.run(scenario())


@pytest.mark.parametrize("query", [{"before": 0}, {"after": -1}, {"limit": 501}, {"before": 2, "after": 0}])
def test_invalid_ordinal_queries_propagate_service_errors_without_replay(query: dict[str, int]) -> None:
    async def scenario() -> None:
        calls = 0

        def handle(request: httpx.Request) -> httpx.Response:
            nonlocal calls
            calls += 1
            assert dict(request.url.params) == {key: str(value) for key, value in query.items()}
            return httpx.Response(
                400,
                json={
                    "error": {
                        "code": "invalid_argument",
                        "message": "Invalid ordinal window",
                        "details": {"field": next(iter(query))},
                        "request_id": None,
                    }
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(APIStatusError) as error:
                await client.runs("run_1").items.get(**query)
            assert error.value.status_code == 400 and error.value.code == "invalid_argument"
        assert calls == 1

    asyncio.run(scenario())


def test_removed_readback_fields_are_not_generated_attributes() -> None:
    from attrs import fields

    assert "display_position" not in {field.name for field in fields(wire.Run)}
    assert "message_history" not in {field.name for field in fields(wire.Thread)}
    assert {field.name for field in fields(wire.RunItems)} == {"run", "items", "complete", "additional_properties"}
    with pytest.raises(KeyError):
        wire.RunItems.from_dict({"run": run_view(), "items": []})
