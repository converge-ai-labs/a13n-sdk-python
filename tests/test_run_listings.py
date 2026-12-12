import asyncio

import httpx

from a13n import Client
from a13n.generated import models as wire
from tests.test_interaction import run_view


def test_run_listing_compact_read_and_aggregate_summary_are_distinct():
    saved = run_view(status="completed")
    fields = "agent_id agent_revision_id attempts created_at current_attempt_id id lineage max_attempts parent_run_id principal_id sealed_at session_id source_entry_id started_at status thread_id trigger updated_at version wait_reason workspace_id".split()
    base = {name: saved[name] for name in fields}
    preview = {"text": "hello", "truncated": False}

    def respond(request):
        match request.url.path:
            case "/api/v1/runs":
                return httpx.Response(200, json={"items": [{**base, "input_preview": preview}], "next_cursor": None})
            case "/api/v1/runs/run_1":
                assert request.url.params["view"] == "compact"
                return httpx.Response(
                    200,
                    json={
                        **base,
                        "view": "compact",
                        "agent_name": "test",
                        "failure": None,
                        "revision_selection": "default",
                        "input": preview,
                        "output": preview,
                        "usage": preview,
                    },
                )
            case "/api/v1/runs/summary":
                assert request.url.params["sealed_after"] == "2026-11-27T12:00:00+00:00"
                return httpx.Response(200, json={"groups": [], "omitted_groups": 0, "total": 0})
            case other:
                raise AssertionError(other)

    async def scenario():
        from datetime import datetime

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            page = await client.runs.list()
            assert isinstance(page, wire.RunPage) and isinstance(page.items[0], wire.RunListItem)
            assert page.items[0].input_preview.text == "hello"
            compact = await client.runs("run_1").get(view=wire.ReadView.COMPACT)
            assert isinstance(compact, wire.RunCompact) and compact.input_.text == "hello"
            summary = await client.runs.summarize(sealed_after=datetime.fromisoformat("2026-11-27T12:00:00+00:00"))
            assert isinstance(summary, wire.RunSummary) and summary.total == 0 and summary.groups == []

    asyncio.run(scenario())


def test_thread_run_pages_are_lazy_and_only_anchor_the_first_request():
    async def scenario():
        requests = []
        fields = "agent_id agent_revision_id attempts created_at current_attempt_id id lineage max_attempts parent_run_id principal_id sealed_at session_id source_entry_id started_at status thread_id trigger updated_at version wait_reason workspace_id".split()
        original = run_view()
        item = {name: original[name] for name in fields}
        item["input_preview"] = {"text": "😀" * 200, "truncated": True}
        item.update(number=501, cost=None, model_calls=0, unpriced_requests=0)

        def respond(request):
            requests.append(request)
            assert "view" not in request.url.params
            assert request.url.params["limit"] == "2"
            if len(requests) < 3:
                assert request.url.params["anchor"] == "run_1"
                assert "cursor" not in request.url.params
            else:
                assert request.url.params["cursor"] == "older"
                assert "anchor" not in request.url.params
            return httpx.Response(
                200,
                json={
                    "items": [item],
                    "total": 10000,
                    "previous_cursor": "newer",
                    "next_cursor": "older" if len(requests) < 3 else None,
                },
            )

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            pages = client.threads("thr_1").runs.list(anchor="run_1", limit=2)
            assert not requests
            page = await pages
            assert isinstance(page, wire.ThreadRunPage)
            assert page.total == 10000
            assert page.previous_cursor == "newer"
            listed = page.items[0]
            assert isinstance(listed, wire.ThreadRunItem)
            assert listed.number == 501
            assert listed.cost is None and listed.model_calls == 0 and listed.unpriced_requests == 0
            assert listed.input_preview.text == "😀" * 200 and listed.input_preview.truncated
            assert not hasattr(listed, "output") and not hasattr(listed, "options")
            assert len(requests) == 1
            assert [item async for item in pages] == [listed, listed]
            assert len(requests) == 3

    asyncio.run(scenario())


def test_metric_sorting_survives_lazy_pagination():
    async def scenario():
        requests = []

        def respond(request):
            requests.append(request)
            assert request.url.params["sort"] == "cost"
            assert request.url.params["direction"] == "asc"
            assert "anchor" not in request.url.params
            if len(requests) % 2 == 0:
                assert request.url.params["cursor"] == "ranked"
            payload = {"items": [], "next_cursor": "ranked" if len(requests) % 2 else None}
            if request.url.path.endswith("/runs"):
                payload.update(total=0, previous_cursor=None)
            return httpx.Response(200, json=payload)

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            pages = client.threads("thr_1").runs.list(
                sort=wire.ListThreadRunsSortType0.COST, direction=wire.ListThreadRunsDirection.ASC
            )
            assert not requests
            assert [item async for item in pages] == []
            sessions = client.sessions.list(sort=wire.ListSessionsSort.COST, direction=wire.ListSessionsDirection.ASC)
            assert len(requests) == 2
            assert [item async for item in sessions] == []

    asyncio.run(scenario())


def test_session_cost_preserves_null_zero_and_decimal_precision():
    for cost in (None, "0", "0.1234567890123456789"):
        session = wire.Session.from_dict(
            {
                "id": "ses_1",
                "auto_recreate_lost_environment": False,
                "workspace_id": "ws_1",
                "created_by_id": "usr_1",
                "labels": {},
                "last_run_id": None,
                "run_count": 0,
                "cost": cost,
                "unpriced_requests": 2,
                "version": 1,
                "created_at": "2026-10-29T00:00:00Z",
                "updated_at": "2026-10-29T00:00:00Z",
            }
        )
        assert session.cost == cost and session.run_count == 0 and session.unpriced_requests == 2
        assert session.to_dict()["cost"] == cost


def test_agent_summarize_preserves_explicit_false():
    for enabled in (False, True):
        config = wire.AgentConfigInput.from_dict({"model": "test", "summarize": enabled})
        assert config.summarize is enabled
        assert config.to_dict()["summarize"] is enabled


def test_browser_app_filter_is_retained_across_cursor_pages():
    async def scenario():
        requests = []

        def respond(request):
            requests.append(request)
            assert request.url.params["app_id"] == "demo.app"
            assert request.url.params["limit"] == "2"
            if len(requests) == 2:
                assert request.url.params["cursor"] == "next"
            return httpx.Response(200, json={"items": [], "next_cursor": "next" if len(requests) == 1 else None})

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            pages = client.browsers.list(app_id="demo.app", limit=2)
            assert [item async for item in pages] == []
            assert len(requests) == 2

    asyncio.run(scenario())


def test_mcp_input_read_and_explicit_response_use_native_routes():
    import json

    async def scenario():
        requests = []
        item = {
            "request_id": "req_1",
            "thread_id": "thr_1",
            "server_id": "mcp_1",
            "mode": "url",
            "message": "Confirm",
            "expires_at": "2026-11-27T12:00:00Z",
            "url": "https://example.com/confirm",
        }

        def respond(request):
            requests.append(request)
            if request.method == "GET":
                return httpx.Response(200, json=[item])
            assert request.method == "POST"
            assert request.url.path == "/api/v1/runs/run_1/mcp-inputs/req_1/response"
            assert json.loads(request.content) == {"action": "decline"}
            return httpx.Response(204)

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            inputs = client.runs("run_1").mcp_inputs
            result = await inputs.list()
            assert result[0].request_id == "req_1"
            assert result[0].url == "https://example.com/confirm"
            assert len(requests) == 1
            await inputs("req_1").decline()
            assert len(requests) == 2

    asyncio.run(scenario())


def test_logout_preserves_both_success_shapes_and_response_evidence():
    async def scenario(status):
        requests = []

        def respond(request):
            requests.append(request)
            assert request.method == "POST" and request.url.path == "/api/v1/auth/logout"
            if status == 200:
                return httpx.Response(
                    200, headers={"X-Request-ID": "logout"}, json={"logout_url": "https://identity.example/logout"}
                )
            return httpx.Response(204, headers={"X-Request-ID": "logout"})

        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            result = await client.with_raw_response.auth.logout()
            assert result.status_code == status and result.request_id == "logout"
            if status == 200:
                assert result.parsed.logout_url == "https://identity.example/logout"
            else:
                assert result.parsed is None
            assert len(requests) == 1

    for status in (200, 204):
        asyncio.run(scenario(status))
