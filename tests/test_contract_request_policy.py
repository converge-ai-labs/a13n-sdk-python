"""Exercise the public raw resource tree against the pinned request policy."""

import asyncio
import importlib
import inspect
import json
from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest

from a13n import BadRequestError, Client, types

CONTRACT = Path(__file__).parents[1] / "contract"
OVERLAY = json.loads((CONTRACT / "sdk-overlay.json").read_text())["operations"]
OPENAPI = json.loads((CONTRACT / "service-100-contract/openapi.json").read_text())
DEVICE_HEADER = OPENAPI["components"]["securitySchemes"]["deviceCredential"]["name"]
ENDPOINTS = {
    path.stem: ".".join(path.relative_to(CONTRACT.parent).with_suffix("").parts)
    for path in (CONTRACT.parent / "a13n/generated/api").glob("*/*.py")
}
ORIGIN = "https://service.example"


def _member(client, row):
    node = client.with_raw_response
    for segment in row["node"]:
        node = node(f"fixture_{segment[1:-1]}") if segment.startswith("{") else getattr(node, segment)
    return getattr(node, row["sdk_method"])


def _login():
    return httpx.Response(
        200,
        json={"principal_id": "fixture_user", "csrf_token": "fixture-csrf"},
        headers={"Set-Cookie": "session=fixture; Secure; Path=/"},
    )


def _reject():
    return httpx.Response(
        400,
        json={"error": {"code": "invalid_argument", "message": "fixture", "request_id": "fixture", "details": {}}},
    )


def test_all_generated_operations_apply_overlay_workspace_and_auth(monkeypatch):
    observed = []
    expected = None
    mode = "session"

    def handle(request):
        if request.url.path.endswith("/auth/login") and expected is None:
            return _login()
        op_id, row, path, native = expected
        assert (request.method, request.url.path) == (row["method"], path), op_id
        h = request.headers
        assert h.get("X-Workspace-ID") == ("ws_selected" if mode == "session" and row["workspace_scoped"] else None), (
            op_id
        )
        assert h.get(DEVICE_HEADER) == ("Bearer fixture-device" if native else None), op_id
        assert h.get("cookie") == ("session=fixture" if mode == "session" and not native else None), op_id
        assert h.get("origin") == (ORIGIN if mode == "session" and not native else None), op_id
        assert h.get("authorization") == ("Bearer fixture-key" if mode == "api_key" and not native else None), op_id
        csrf = mode == "session" and not native and row["method"] not in {"GET", "HEAD", "OPTIONS"}
        assert h.get("x-csrf-token") == ("fixture-csrf" if csrf else None), op_id
        observed.append(op_id)
        return _reject()

    async def run_matrix(client, operations):
        nonlocal expected
        for op_id in operations:
            row = OVERLAY[op_id]
            operation = OPENAPI["paths"][row["path"]][row["method"].lower()]
            native = any("deviceCredential" in entry for entry in operation.get("security", ()))
            path = row["path"].format_map(
                {segment[1:-1]: f"fixture_{segment[1:-1]}" for segment in row["node"] if segment.startswith("{")}
            )
            expected = op_id, row, path, native
            endpoint = importlib.import_module(ENDPOINTS[op_id.replace("__", "_")])
            member = _member(client, row)
            params = inspect.signature(member).parameters
            assert ("device_credential" in params) is native, op_id
            kwargs = {name: None for name, p in params.items() if p.default is p.empty}
            if native:
                assert params["device_credential"].annotation == "str"
                kwargs["device_credential"] = "fixture-device"
            # The HTTP builders have their own payload/literal tests. Here the
            # overlay-selected public method and actual transport own policy.
            with monkeypatch.context() as patch:
                patch.setattr(
                    endpoint,
                    "build_request",
                    lambda http_method=row["method"], url=path, **_: {"method": http_method, "url": url},
                )
                with pytest.raises(BadRequestError):
                    result = member(**kwargs)
                    if inspect.isawaitable(result):
                        await result
                    else:
                        async with result:
                            pytest.fail("Fixture should have rejected the request")

    async def scenario():
        nonlocal mode, expected
        injected = {
            "Authorization": "injected",
            "X-Workspace-ID": "injected",
            "X-CSRF-Token": "injected",
            "Origin": "https://unrelated.example",
            DEVICE_HEADER: "injected",
        }
        async with httpx.AsyncClient(transport=httpx.MockTransport(handle), headers=injected) as http:
            async with await Client.login_session(
                ORIGIN, email="fixture@example.test", password="fixture", http_client=http
            ) as login:
                await run_matrix(login.with_workspace("ws_selected"), OVERLAY)
            assert set(observed) == OVERLAY.keys()
            assert sum(row["workspace_scoped"] for row in OVERLAY.values()) == 371
            keys = ["claim_client_pairing", "recognize_client_pairing", "get_model_catalog", "list_provider_types"]
            mode = "api_key"
            async with Client(ORIGIN, "fixture-key", http_client=http) as api_key:
                await run_matrix(api_key, keys)
            mode = "public"
            async with Client.public(ORIGIN, http_client=http) as public:
                await run_matrix(public, keys[:2])
        expected = None

    asyncio.run(scenario())


def test_catalog_api_key_and_distinct_cookie_scopes_send_exact_wire_headers():
    observed = []

    def handle(request):
        if request.url.path.endswith("/auth/login"):
            return _login()
        observed.append((request.url.path, request.headers.get("X-Workspace-ID"), request.headers.get("Authorization")))
        if request.url.path.endswith("/model-catalog"):
            return httpx.Response(200, json={"items": [], "status": "ready"})
        return httpx.Response(200, json={"items": []})

    async def read(client):
        assert isinstance(await client.models.catalog.list(), types.ModelCatalog)
        assert isinstance(
            await client.providers.types(types.ListProviderTypesKind.MODEL).list(), types.ProviderTypePage
        )

    async def scenario():
        transport = httpx.MockTransport(handle)
        async with await Client.login_session(
            ORIGIN, email="fixture@example.test", password="fixture", transport=transport
        ) as login:
            alpha, beta = login.with_workspace("ws_a"), login.with_workspace("ws_b")
            for client in (alpha, beta, login, alpha):
                await read(client)
        async with Client(ORIGIN, "bound-key", transport=transport) as api_key:
            await read(api_key)

    asyncio.run(scenario())
    endpoints = ("/api/v1/model-catalog", "/api/v1/provider-types/model")
    assert observed == [
        (endpoint, ws, auth)
        for ws, auth in [("ws_a", None), ("ws_b", None), (None, None), ("ws_a", None), (None, "Bearer bound-key")]
        for endpoint in endpoints
    ]


def test_native_pairing_builders_do_not_embed_device_credentials_in_json():
    async def scenario():
        def handle(request):
            assert request.headers[DEVICE_HEADER] == "Bearer fixture-device"
            assert "authorization" not in request.headers
            assert request.url.query == b""
            body = json.loads(request.content)
            if request.url.path.endswith("/claim"):
                assert body == {"device_id": "device", "name": "Fixture", "default_working_directory": "/workspace"}
            else:
                assert request.url.path.endswith("/recognize")
                assert body == {"device_id": "device", "environment_id": "env_fixture"}
            return _reject()

        transport = httpx.MockTransport(handle)
        claim = types.DeviceClaim(device_id="device", name="Fixture", default_working_directory="/workspace")
        recognize = types.Recognition(device_id="device", environment_id="env_fixture")
        for url in (ORIGIN, "http://127.0.0.1:8000"):
            async with Client(url, "bound-key", transport=transport) as client:
                pairing = client.environments.clients.pairings("pairing_fixture")
                with pytest.raises(BadRequestError):
                    await pairing.claim(body=claim, device_credential="fixture-device")
                with pytest.raises(BadRequestError):
                    await pairing.recognize(body=recognize, device_credential="fixture-device")
        async with Client.public("http://service.example", transport=transport) as client:
            with pytest.raises(ValueError, match="requires HTTPS"):
                await client.environments.clients.pairings("pairing_fixture").claim(
                    body=claim, device_credential="fixture-device"
                )

    asyncio.run(scenario())


def test_app_catalog_keeps_nonempty_provider_type_references():
    item = {
        "app_id": "app_fixture",
        "name": "Fixture",
        "distribution": "fixture",
        "version": "1.0.0",
        "enabled": True,
        "factory_keys": ["fixture-model"],
        "frontend": None,
        "provider_types": [{"kind": "model", "type": "fixture-model"}],
    }

    def handle(request):
        assert request.url.path.endswith("/organizations/org_fixture/app-plugins")
        return httpx.Response(200, json={"id": "org_fixture", "items": [item], "version": 1, "permissions": []})

    async def scenario():
        async with Client(ORIGIN, "fixture", transport=httpx.MockTransport(handle)) as client:
            [app] = (await client.organizations("org_fixture").app_plugins.list()).items
            assert type(app) is types.AppView
            [provider] = app.provider_types
            assert type(provider) is types.ProviderTypeRef and provider.kind is types.ProviderKind.MODEL
            assert app.to_dict() == item

    asyncio.run(scenario())


def test_trace_skill_filters_reach_list_and_search_with_a_configured_backend():
    observed = []

    def handle(request):
        observed.append(request.url.path)
        assert request.url.params["skill_available"] == "available-skill"
        assert request.url.params["skill_accessed"] == "accessed-skill"
        page = {"items": [], "next_cursor": None}
        if request.url.path.endswith("/search"):
            page.update(total=0, collected_at="2026-12-13T00:00:00+00:00")
        return httpx.Response(200, json=page)

    async def scenario():
        async with Client(ORIGIN, "fixture", transport=httpx.MockTransport(handle)) as client:
            filters = {"skill_available": "available-skill", "skill_accessed": "accessed-skill"}
            listed = await client.traces.list(**filters)
            searched = await client.traces.search.list(
                started_after=datetime(2026, 12, 12, tzinfo=UTC),
                started_before=datetime(2026, 12, 13, tzinfo=UTC),
                **filters,
            )
            assert isinstance(listed, (types.SpanPage, types.SpanReadPage)) and not listed.items
            assert isinstance(searched, types.TraceSearchPage) and not searched.items and searched.total == 0

    asyncio.run(scenario())
    assert observed == ["/api/v1/traces", "/api/v1/traces/search"]
