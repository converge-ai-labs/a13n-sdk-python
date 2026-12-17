import asyncio
import importlib.util
import json
import sys
from pathlib import Path

import httpx
import pytest

from a13n import Client
from tests.test_service_023 import budget_view

SPEC = importlib.util.spec_from_file_location("service_acceptance", Path(__file__).parents[1] / "service_acceptance.py")
assert SPEC is not None and SPEC.loader is not None
service_acceptance = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = service_acceptance
SPEC.loader.exec_module(service_acceptance)


FIXTURE_ENV = (
    "A13N_SERVICE_URL",
    "A13N_API_KEY",
    "A13N_AGENT",
    "A13N_CLIENT_TOOL_AGENT",
    "A13N_ASYNC_TOOL_AGENT",
    "A13N_LOGIN_CREDENTIALS_FILE",
)


@pytest.mark.parametrize("missing", FIXTURE_ENV)
def test_acceptance_requires_explicit_fixture_environment(monkeypatch, missing):
    for name in FIXTURE_ENV:
        monkeypatch.setenv(name, "fixture")
    monkeypatch.delenv(missing)
    with pytest.raises(RuntimeError, match=missing):
        asyncio.run(service_acceptance.verify())


@pytest.mark.parametrize(
    ("preview", "status"), [("", "not_observed"), ("Hello", "partial"), (service_acceptance.HELLO, "complete")]
)
def test_preview_status_does_not_require_complete_live_output(preview, status):
    assert service_acceptance.preview_status(preview) == status


def test_preview_status_rejects_nonprefix_output():
    with pytest.raises(AssertionError, match="not a prefix"):
        service_acceptance.preview_status("elsewhere")


@pytest.mark.parametrize("fail_after_update", [False, True])
def test_verify_budgets_exercises_wire_lifecycle_and_cleans_up_after_failure(fail_after_update):
    path = "/api/v1/budgets"
    budget_path = f"{path}/bgt_fixture"
    state = None
    calls = []

    def error(status, code):
        return httpx.Response(status, json={"error": {"code": code, "message": code, "details": {}}})

    def respond(request):
        nonlocal state
        route = (request.method, request.url.path)
        calls.append(route)
        if route == ("POST", path):
            assert json.loads(request.content) == {
                "scope": "workspace",
                "metric": "usd",
                "period": "day",
                "mode": "notify",
                "limit_amount": "25.50",
                "warning_percent": 80,
            }
            assert "if-match" not in request.headers
            state = budget_view()
            return httpx.Response(201, headers={"ETag": '"bgt_fixture:1"'}, json=state)
        if route == ("GET", path):
            assert dict(request.url.params) == {"scope": "workspace"}
            return httpx.Response(200, json={"items": [state], "next_cursor": None})
        if state is None:
            assert route == ("GET", budget_path)
            return error(404, "not_found")
        etag = f'"bgt_fixture:{state["version"]}"'
        if route == ("GET", budget_path):
            assert "if-match" not in request.headers
            return httpx.Response(200, headers={"ETag": etag}, json=state)
        if request.headers["If-Match"] != etag:
            assert route == ("DELETE", budget_path) and request.headers["If-Match"] == '"bgt_fixture:2"'
            return error(412, "precondition_failed")
        if route == ("PATCH", budget_path):
            assert json.loads(request.content) == {"limit_amount": 50, "warning_percent": None}
            state = budget_view(2, limit_amount="50", warning_percent=None)
            return httpx.Response(200, headers={"ETag": '"bgt_fixture:2"'}, json=state)
        if route == ("POST", f"{budget_path}/reset"):
            assert not request.content
            state = {**state, "version": 3, "last_reset_at": "2026-12-16T12:00:00Z"}
            etag = '"bgt_fixture:3"'
            # A successful mutation with an invalid response invariant still
            # requires cleanup with the budget's current ETag.
            return httpx.Response(200, headers={"ETag": '"unexpected:1"' if fail_after_update else etag}, json=state)
        assert route == ("DELETE", budget_path)
        state = None
        return httpx.Response(204)

    async def scenario():
        async with Client.public("https://service.example", transport=httpx.MockTransport(respond)) as client:
            if fail_after_update:
                with pytest.raises(AssertionError):
                    await service_acceptance.verify_budgets(client)
            else:
                await service_acceptance.verify_budgets(client)

    asyncio.run(scenario())
    assert state is None
    assert calls[:5] == [
        ("POST", path),
        ("GET", path),
        ("GET", budget_path),
        ("PATCH", budget_path),
        ("POST", f"{budget_path}/reset"),
    ]
    assert calls[5:] == (
        [("GET", budget_path), ("DELETE", budget_path)]
        if fail_after_update
        else [("DELETE", budget_path), ("DELETE", budget_path), ("GET", budget_path)]
    )


def test_verify_toolsets_and_model_catalog_decode_live_response_shapes():
    calls = []

    def respond(request):
        assert request.method == "GET"
        calls.append(request.url.path)
        match request.url.path:
            case "/api/v1/toolsets":
                assert request.url.params.get_list("connection_ids") == ["con_fixture"]
                return httpx.Response(
                    200,
                    json={
                        "items": [],
                        "discovery_defaults": {},
                        "discovery_sources": [
                            {
                                "kind": "connections",
                                "id": "con_fixture",
                                "display_name": "Fixture",
                                "description": "Tools",
                                "group_name": "conn-fixture",
                                "fallback_group_name": "conn-fixture",
                                "default_tool_prefix": False,
                            }
                        ],
                    },
                )
            case "/api/v1/provider-types/model":
                return httpx.Response(
                    200,
                    json={
                        "items": [
                            {
                                "type": "fixture",
                                "display_name": "Fixture",
                                "authentication": {},
                                "configuration_schema": {},
                                "credential_schema": None,
                                "setup_label": None,
                                "setup_url": None,
                                "supports_test": False,
                            }
                        ]
                    },
                )
            case "/api/v1/model-catalog":
                return httpx.Response(200, json={"items": [], "status": "unavailable"})
            case path:
                pytest.fail(f"Unexpected catalog route {path}")

    async def scenario():
        async with Client.public("https://service.example", transport=httpx.MockTransport(respond)) as client:
            await service_acceptance.verify_toolset_discovery(client, "con_fixture")
            await service_acceptance.verify_catalogs(client)

    asyncio.run(scenario())
    assert calls == ["/api/v1/toolsets", "/api/v1/provider-types/model", "/api/v1/model-catalog"]
