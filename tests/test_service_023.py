"""Service 0.23.0 wire and generated interface regressions."""

import asyncio
import json

import httpx
import pytest

from a13n import Client, ConflictError, types
from a13n.events import CustomEvent
from a13n.generated import models
from a13n.generated.types import OMIT
from codegen.generate import SNAPSHOT
from tests.test_session_streaming import session_delta
from tests.test_streaming import sse

BUDGET_BODY = {"scope": "workspace", "metric": "usd", "period": "day", "mode": "notify"}


def budget_view(version=1, **changes):
    now = "2026-12-16T12:00:00Z"
    return {
        **BUDGET_BODY,
        "id": "bgt_fixture",
        "agent_id": None,
        "as_of": now,
        "blocking": False,
        "created_at": now,
        "created_by_id": "usr_fixture",
        "effective_start": now,
        "enabled": True,
        "last_reset_at": None,
        "limit_amount": "25.50",
        "organization_id": "org_fixture",
        "period_end": "2026-12-17T00:00:00Z",
        "period_start": "2026-12-16T00:00:00Z",
        "principal_id": None,
        "progress_percent": 0,
        "requests": 0,
        "reset_day": None,
        "reset_hour": 0,
        "spent_amount": "0",
        "state": "normal",
        "target_active": True,
        "target_name": "Fixture",
        "timezone": "UTC",
        "unpriced_requests": 0,
        "updated_at": now,
        "updated_by_id": "usr_fixture",
        "version": version,
        "warning_percent": 80,
        "workspace_id": "wsp_fixture",
        **changes,
    }


@pytest.mark.parametrize("amount", [10, 25.5, "10.50"])
def test_budget_decimal_input_preserves_representation(amount):
    for model, body in ((types.BudgetCreate, BUDGET_BODY), (types.BudgetUpdate, {})):
        payload = {**body, "limit_amount": amount}
        decoded = model.from_dict(payload)
        assert type(decoded.limit_amount) is type(amount)
        assert json.dumps(decoded.to_dict(), sort_keys=True) == json.dumps(payload, sort_keys=True)
    assert models.BudgetCreate is types.BudgetCreate


@pytest.mark.parametrize("amount", [None, True, False])
def test_budget_input_rejects_null_or_bool_limit_instead_of_serializing_it(amount):
    with pytest.raises(ValueError):
        types.BudgetCreate.from_dict({**BUDGET_BODY, "limit_amount": amount})
    with pytest.raises(ValueError):
        types.BudgetUpdate.from_dict({"limit_amount": amount})
    with pytest.raises(ValueError):
        types.BudgetUpdate(limit_amount=amount).to_dict()
    created = types.BudgetCreate.from_dict({**BUDGET_BODY, "limit_amount": 10})
    created.limit_amount = amount
    with pytest.raises(ValueError):
        created.to_dict()


def test_budget_patch_distinguishes_omission_null_and_falsey_values():
    omitted = types.BudgetUpdate.from_dict({})
    assert omitted.to_dict() == {}
    assert omitted.limit_amount is omitted.reset_day is omitted.warning_percent is OMIT
    for reset_day, warning_percent in ((None, None), (4, 60)):
        data = {
            "enabled": False,
            "limit_amount": 0,
            "mode": "block",
            "period": "month",
            "reset_day": reset_day,
            "reset_hour": 0,
            "timezone": "UTC",
            "warning_percent": warning_percent,
        }
        assert json.dumps(types.BudgetUpdate.from_dict(data).to_dict()) == json.dumps(data)
    for name in ("enabled", "limit_amount", "mode", "period", "reset_hour", "timezone"):
        with pytest.raises(ValueError, match=name):
            types.BudgetUpdate.from_dict({name: None})
        with pytest.raises(ValueError, match=name):
            types.BudgetUpdate(**{name: None}).to_dict()


def test_budget_list_forwards_filters_and_cursor_and_retries_reads():
    async def scenario():
        queries = []

        def respond(request):
            if request.method == "POST" and request.url.path == "/api/v1/auth/login":
                return httpx.Response(200, json={"principal_id": "usr_fixture", "csrf_token": "fixture-csrf"})
            assert request.method == "GET" and request.url.path == "/api/v1/budgets"
            assert request.headers["x-workspace-id"] == "wsp_fixture"
            queries.append(dict(request.url.params))
            if len(queries) == 1:
                return httpx.Response(503)
            if request.url.params["cursor"] == "starting":
                return httpx.Response(200, json={"items": [budget_view()], "next_cursor": "next"})
            return httpx.Response(200, json={"items": [budget_view(id="bgt_next")], "next_cursor": None})

        async with await Client.login_session(
            "https://service.example",
            email="person@example.com",
            password="fixture",
            transport=httpx.MockTransport(respond),
        ) as client:
            rows = client.with_workspace("wsp_fixture").budgets.list(
                scope=types.BudgetScope.SERVICE_ACCOUNT,
                agent_id="agt_fixture",
                principal_id="sa_fixture",
                cursor="starting",
                limit=1,
            )
            assert [row.id async for row in rows] == ["bgt_fixture", "bgt_next"]
        expected = {"scope": "service_account", "agent_id": "agt_fixture", "principal_id": "sa_fixture", "limit": "1"}
        assert queries == [{**expected, "cursor": cursor} for cursor in ["starting", "starting", "next"]]

    asyncio.run(scenario())


def test_periodic_budget_conflict_preserves_details_and_lifecycle_kinds():
    details = {"kind": "budget", "reason": "budget_exceeded", "resets_at": "2026-12-17T00:00:00+00:00"}

    async def scenario():
        def respond(_request):
            return httpx.Response(
                409, json={"error": {"code": "conflict", "message": "Budget exceeded", "details": details}}
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(respond)) as client:
            with pytest.raises(ConflictError) as caught:
                await client.agents("agt_fixture").submit("Hello")
        assert caught.value.status_code == 409 and caught.value.code == types.ErrorCode.CONFLICT
        assert caught.value.details == details

    asyncio.run(scenario())
    assert types.LifecycleKind.BUDGET_WARNING.value == "budget.warning"
    assert types.LifecycleKind.BUDGET_EXCEEDED.value == "budget.exceeded"


@pytest.mark.parametrize("prefix", [True, False, "my_prefix"])
def test_mcp_and_connector_prefixes_round_trip_by_exact_type(prefix):
    for model, body in (
        (types.McpConfig, {"url": "https://mcp.example/mcp"}),
        (types.ConnectorConfig, {"app": "github", "actions": []}),
    ):
        assert model.from_dict(body).tool_prefix is OMIT  # Let Service apply its default.
        assert model.from_dict(body).to_dict() == body
        wire = {**body, "tool_prefix": prefix}
        decoded = model.from_dict(wire)
        assert type(decoded.tool_prefix) is type(prefix)
        assert decoded.to_dict() == wire


@pytest.mark.parametrize("prefix,explicit", [(True, True), (False, False), ("github", True), (None, None)])
def test_connection_selection_prefix_round_trips(prefix, explicit):
    wire = {"connection_id": "con_fixture", "tool_prefix": prefix, "tool_prefix_explicit": explicit}
    selection = types.ConnectionSelection.from_dict(wire)
    assert type(selection.tool_prefix) is type(prefix)
    assert selection.tool_prefix_explicit is explicit
    assert selection.to_dict() == wire
    assert types.ConnectionSelection(connection_id="con_fixture").to_dict() == {"connection_id": "con_fixture"}


@pytest.mark.parametrize("prefix,fallback", [("github", "conn-fixture"), (False, "conn-fixture"), (None, None)])
def test_discovery_defaults_support_literal_false_null_and_string(prefix, fallback):
    base = {
        "id": "con_fixture",
        "description": "Tools",
        "display_name": "Fixture",
        "group_name": None,
        "kind": "connections",
    }
    wire = {**base, "default_tool_prefix": prefix, "fallback_group_name": fallback}
    source = types.DiscoverySource.from_dict(wire)
    assert type(source.default_tool_prefix) is type(prefix) and source.fallback_group_name == fallback
    assert source.to_dict() == wire
    assert types.DiscoverySource.from_dict(base).to_dict() == base
    for invalid in (True, 0):
        with pytest.raises(ValueError, match="does not match its Service union branch"):
            types.DiscoverySource.from_dict({**wire, "default_tool_prefix": invalid})
        source.default_tool_prefix = invalid
        with pytest.raises(ValueError, match="does not match its Service union branch"):
            source.to_dict()


def test_platform_groups_and_connection_selection_are_shared_with_session_stream():
    schemas = json.loads((SNAPSHOT / "openapi.json").read_text())["components"]["schemas"]
    session = json.loads((SNAPSHOT / "session-stream.schema.json").read_text())["$defs"]
    groups = [value.value for value in types.PlatformGroup]
    assert len(groups) == 13 and set(groups) == set(schemas["PlatformGroup"]["enum"]) == set(
        session["PlatformGroup"]["enum"]
    )
    payload = {"description": "Resource discovery", "platform_groups": groups}
    assert types.ToolSearchGroup.from_dict(payload).platform_groups == list(types.PlatformGroup)
    assert types.ToolSearchGroup.from_dict(payload).to_dict() == payload
    for field in ("tool_prefix", "tool_prefix_explicit"):
        assert (
            session["ConnectionSelection"]["properties"][field]["anyOf"]
            == schemas["ConnectionSelection"]["properties"][field]["anyOf"]
        )
    assert session["ToolSearchGroup"]["properties"]["platform_groups"]["items"]["$ref"] == "#/$defs/PlatformGroup"


def test_service_defaults_and_audio_input_round_trip():
    schemas = json.loads((SNAPSHOT / "openapi.json").read_text())["components"]["schemas"]
    for name in ("McpConfig", "ConnectorConfig"):
        assert schemas[name]["properties"]["tool_prefix"]["default"] is True
    assert schemas["AudioInputPolicy"]["properties"]["max_audio_bytes"]["default"] == 10485760
    for model in (types.HarnessModelCharacteristicsInput, types.HarnessModelCharacteristicsOutput):
        assert model.from_dict({}).audio_input is OMIT
        assert model.from_dict({"audio_input": {}}).audio_input.max_audio_bytes is OMIT
        payload = {"audio_input": {"max_audio_bytes": 2048}}
        decoded = model.from_dict(payload)
        assert isinstance(decoded.audio_input, types.AudioInputPolicy) and decoded.audio_input.max_audio_bytes == 2048
        assert decoded.to_dict() == payload


@pytest.mark.parametrize("resource", ["sessions", "threads"])
def test_sse_desktop_overlay_custom_event_is_not_dropped(resource):
    async def scenario():
        snapshot = {"revision": 3, "items": [], "target": None, "virtual_cursor": None, "ttl_ms": None}
        event = {
            "type": "CUSTOM",
            "name": "a13n.desktop.overlay",
            "value": {"event": {"kind": "a13n.desktop.overlay", "payload": snapshot}},
        }
        delta = {**session_delta(), "event": event, "item": None}
        if resource == "threads":
            delta.pop("thread_id")
        content = sse("delta", delta, "1-0" if resource == "threads" else None)
        transport = httpx.MockTransport(
            lambda _: httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=content)
        )
        async with Client.public("https://service.example", transport=transport) as client:
            async with getattr(client, resource)("fixture").stream() as stream:
                frame = await anext(stream)
        assert isinstance(frame.event, CustomEvent)
        assert frame.event.name == "a13n.desktop.overlay" and frame.event.value == event["value"]
        assert frame.event.raw == event
        assert (frame.data.item if resource == "sessions" else frame.item) is None

    asyncio.run(scenario())
