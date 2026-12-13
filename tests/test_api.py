import asyncio
import inspect
import json
import logging
from datetime import UTC, datetime, timedelta
from email.utils import format_datetime

import httpx
import pytest

import a13n
from a13n import (
    APIStatusError,
    Client,
    ConflictError,
    InternalServerError,
    PreconditionFailedError,
    RateLimitError,
    UnexpectedResponseError,
    UnknownOutcomeError,
    types,
)
from tests.test_interaction import NOW


def test_explicit_url_never_inherits_environment_credential_and_public_drops_defaults(monkeypatch):
    monkeypatch.setenv("A13N_SERVICE_URL", "https://service.example")
    monkeypatch.setenv("A13N_API_KEY", "env-fixture-key")
    with pytest.raises(ValueError, match="A13N_API_KEY"):
        Client(service_url="https://other.example")

    async def scenario():
        calls = []

        def handle(request):
            calls.append(request)
            return httpx.Response(200, json={"status": "ok"}, headers={"X-Request-ID": "req_000"})

        async with httpx.AsyncClient(
            base_url="https://unrelated.example",
            transport=httpx.MockTransport(handle),
            headers={"Authorization": "default-auth", "Cookie": "default-cookie", "X-CSRF-Token": "default-csrf"},
            auth=httpx.BasicAuth("default-account", "default-password"),
            follow_redirects=True,
        ) as transport:
            async with Client.public("https://service.example/prefix", http_client=transport) as public:
                raw = await public.with_raw_response.health()
                assert raw.status_code == 200 and raw.request_id == "req_000"
                assert not any(h in calls[-1].headers for h in ("authorization", "cookie", "x-csrf-token"))
                assert calls[-1].url == "https://service.example/prefix/healthz"
            assert not transport.is_closed
            async with Client(http_client=transport) as client:
                await client.health()
                assert calls[-1].headers["Authorization"] == "Bearer env-fixture-key"
                assert "cookie" not in calls[-1].headers
            assert not transport.is_closed

    asyncio.run(scenario())
    monkeypatch.delenv("A13N_API_KEY")
    with pytest.raises(ValueError, match="A13N_API_KEY"):
        Client()
    assert not hasattr(a13n, "SyncClient") and not hasattr(a13n, "UNSET")


def test_login_scoped_clients_share_cookie_and_csrf_without_scoping_unrelated_routes(caplog):
    async def scenario():
        requests, events = [], []

        def handle(req):
            requests.append(req)
            if req.url.path.endswith("/auth/login"):
                assert json.loads(req.content) == {"email": "person@example.com", "password": "fixture-password"}
                return httpx.Response(
                    200,
                    json={"principal_id": "usr", "csrf_token": "fixture-csrf"},
                    headers={"set-cookie": "session=fixture-session; Path=/; Secure"},
                )
            if req.url.path.endswith("/agents"):
                if req.method == "GET":
                    return httpx.Response(200, json={"items": [], "next_cursor": None})
                return httpx.Response(409, json={"error": {"code": "conflict", "message": "already exists"}})
            return httpx.Response(200, json={"status": "ok"})

        async def on_response(event):
            events.append(event)

        async with await Client.login_session(
            "https://service.example/base",
            email="person@example.com",
            password="fixture-password",
            transport=httpx.MockTransport(handle),
            on_request=events.append,
            on_response=on_response,
        ) as login:
            scoped = login.with_options(workspace="ws_a")
            await scoped.agents.list()
            await login.agents.list()
            await scoped.health()
            assert "x-workspace-id" not in requests[0].headers
            assert requests[1].headers["x-workspace-id"] == "ws_a"
            assert all("x-workspace-id" not in req.headers for req in requests[2:])
            assert requests[1].headers["cookie"] == "session=fixture-session"
            assert requests[1].headers["origin"] == "https://service.example"
            with pytest.raises(ConflictError):
                await scoped.agents.create(
                    body=types.AgentCreate(config=types.AgentConfigInput(model="example"), name="fixture")
                )
            assert requests[-1].headers["x-csrf-token"] == "fixture-csrf"
            assert requests[-1].headers["cookie"] == requests[1].headers["cookie"]
            assert all("authorization" not in request.headers for request in requests)
            assert not hasattr(scoped, "api")
            observed = caplog.text + repr(events) + repr(login._auth)
            assert all(value not in observed for value in ("fixture-password", "fixture-session", "fixture-csrf"))

    with caplog.at_level(logging.DEBUG, logger="a13n"):
        asyncio.run(scenario())
    with pytest.raises(ValueError, match="login session"):
        Client.public("https://service.example").with_options(workspace="ws_a")


def test_unexpected_redirect_is_not_followed_even_with_injected_client():
    async def scenario():
        requests = []

        def handle(req):
            requests.append(req)
            return httpx.Response(302, headers={"Location": "https://elsewhere.example/"})

        async with httpx.AsyncClient(follow_redirects=True, transport=httpx.MockTransport(handle)) as http:
            client = Client("https://service.example", "fixture-key", http_client=http)
            with pytest.raises(UnexpectedResponseError, match="302"):
                await client.health()
            assert len(requests) == 1

    asyncio.run(scenario())


def test_retry_uses_overlay_evidence_and_never_repeats_if_match_write():
    async def scenario():
        requests = []

        def handle(req):
            requests.append(req)
            if req.url.path.endswith("/healthz"):
                if len(requests) <= 2:
                    return httpx.Response(503, headers={"Retry-After": "0"})
                return httpx.Response(200, json={"status": "ok"})
            return httpx.Response(
                412,
                headers={"X-Request-ID": "req_123"},
                json={
                    "error": {
                        "code": "precondition_failed",
                        "message": "stale file",
                        "details": {
                            "reason": "stale",
                            "current_etag": '"file_1:2"',
                        },
                    }
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            await client.health()
            assert len(requests) == 3
            entry = client.memories("mem").files("notes/a.md")
            with pytest.raises(PreconditionFailedError) as exc:
                await entry.replace(body=types.MemoryFileReplace(content="text"), if_match='"file_1:1"')
            assert len(requests) == 4
            assert requests[-1].url.raw_path == b"/api/v1/memories/mem/files/notes%2Fa.md"
            assert requests[-1].headers["if-match"] == '"file_1:1"'
            assert exc.value.reason == "stale" and exc.value.request_id == "req_123"
            assert "current_etag" in str(exc.value)
            assert inspect.signature(entry.replace).parameters["if_match"].default is inspect.Parameter.empty
            restore = client.memories("mem").revisions(2).restore
            assert inspect.signature(restore).parameters["if_match"].default is not inspect.Parameter.empty

    asyncio.run(scenario())


def test_retriable_keyed_submission_preserves_key_and_payload_then_reports_unknown_outcome(monkeypatch):
    async def scenario():
        requests = []

        def handle(req):
            requests.append(req)
            raise httpx.ReadError("fixture transport cut", request=req)

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(UnknownOutcomeError) as exc:
                await client.agents("agt").submit("hello", idempotency_key="key-123")
            assert exc.value.idempotency_key == "key-123"
            assert isinstance(exc.value.__cause__, httpx.ReadError)
            assert len(requests) == 3
            assert len({req.content for req in requests}) == 1
            assert {req.headers["idempotency-key"] for req in requests} == {"key-123"}

    monkeypatch.setattr("a13n.client._retry_delay", lambda *_: 0)
    asyncio.run(scenario())


def test_empty_page_with_cursor_and_repeated_cursor_guard():
    async def scenario():
        seen = []

        def handle(req):
            seen.append(req.url.params.get("cursor"))
            return httpx.Response(200, json={"items": [], "next_cursor": "continue"})

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            assert (await client.schedules.list(limit=1)).next_cursor == "continue"
            with pytest.raises(UnexpectedResponseError, match="repeated"):
                _ = [item async for item in client.schedules.list(limit=1)]
            assert seen == [None, None, "continue"]

    asyncio.run(scenario())


def test_catalog_hybrid_reads_page_with_cursor_and_full_catalog_without_cursor():
    async def scenario():
        seen = []

        def handle(req):
            cursor = req.url.params.get("cursor")
            seen.append(cursor)
            page = {"items": [], "status": "ready"}
            if "limit" in req.url.params:
                page["next_cursor"] = "more" if cursor is None else None
            return httpx.Response(200, json=page)

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            assert isinstance(await client.models.catalog.list(), types.ModelCatalog)
            assert isinstance(await client.models.catalog.list(limit=1), types.ModelCatalogPage)
            assert [item async for item in client.models.catalog.list(limit=1)] == []
            assert seen == [None, None, None, "more"]

    asyncio.run(scenario())


def test_upload_retries_safe_asset_creation_without_a_second_idempotency_header():
    async def scenario():
        requests = []

        def handle(req):
            requests.append(req)
            if req.url.path.endswith("/uploads"):
                assert b'filename="f.png"' in req.content and b"image/png" in req.content
                return httpx.Response(
                    200,
                    json={
                        "upload_id": "upl_1",
                        "size": 4,
                        "digest": "sha",
                        "filename": "f.png",
                        "content_type": "image/png",
                    },
                )
            if len(requests) == 2:
                return httpx.Response(503, headers={"Retry-After": "0"})
            return httpx.Response(
                200,
                json={
                    "id": "asset_1",
                    "size": 4,
                    "digest": "sha",
                    "content_type": "image/png",
                    "name": "f.png",
                    "source": None,
                    "workspace_id": "ws",
                    "retired_at": None,
                    "created_at": NOW,
                    "updated_at": NOW,
                    "created_by_id": "usr",
                    "version": 1,
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            asset = await client.assets.upload(b"fake", filename="f.png", idempotency_key="fixture")
            assert asset.id == "asset_1" and asset.etag == '"asset_1:1"'
        assert requests[0].headers["idempotency-key"] == "fixture:upload"
        assert len(requests) == 3 and all("idempotency-key" not in req.headers for req in requests[1:])
        assert requests[1].content == requests[2].content == b'{"name":"f.png","upload_id":"upl_1"}'

    asyncio.run(scenario())


def service_error(status, *, retry_after="0", request_id="req_fixture"):
    return httpx.Response(
        status,
        headers={"Retry-After": retry_after},
        json={
            "error": {
                "code": "fixture_error",
                "message": "Service rejected the request",
                "details": {},
                "request_id": request_id,
            }
        },
    )


@pytest.mark.parametrize(("delay", "timeout"), [(90, 300), (45, 1)])
@pytest.mark.parametrize("date_header", [False, True])
def test_retry_after_beyond_delay_cap_or_deadline_preserves_status(delay, timeout, date_header):
    async def scenario():
        seen = []
        header = (
            format_datetime(datetime.now(UTC) + timedelta(seconds=delay), usegmt=True) if date_header else str(delay)
        )

        def handle(request):
            seen.append(request)
            return service_error(429, retry_after=header, request_id="req_limit")

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), timeout=timeout
        ) as client:
            async with asyncio.timeout(2):
                with pytest.raises(RateLimitError) as caught:
                    await client.health()
            assert caught.value.status_code == 429 and caught.value.request_id == "req_limit"
            assert caught.value.headers["Retry-After"] == header and caught.value.retry_after == header
        assert len(seen) == 1

    asyncio.run(scenario())


@pytest.mark.parametrize("status", [408, 500, 502, 503, 504])
@pytest.mark.parametrize("last_attempt", ["infra", "connect", "rejected"])
def test_ambiguous_write_response_survives_retry_exhaustion(status, last_attempt):
    async def scenario():
        seen = []

        def handle(request):
            seen.append(request)
            if len(seen) == 1 or last_attempt == "infra":
                return httpx.Response(
                    status, text="gateway failure", headers={"Retry-After": "0", "X-Request-ID": "req_gateway"}
                )
            if last_attempt == "connect":
                raise httpx.ConnectError("fixture connection failed", request=request)
            return service_error(409, request_id="req_rejected")

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), max_retries=1
        ) as client:
            with pytest.raises(UnknownOutcomeError) as caught:
                await client.agents("agt").submit("hello", idempotency_key="retry-key")
        assert len(seen) == 2 and {r.headers["idempotency-key"] for r in seen} == {"retry-key"}
        assert caught.value.idempotency_key == "retry-key"
        assert isinstance(caught.value.evidence, APIStatusError)
        assert caught.value.evidence.status_code == status and caught.value.evidence.request_id == "req_gateway"
        if last_attempt == "rejected":
            assert isinstance(caught.value.__cause__, ConflictError)

    asyncio.run(scenario())


def test_authoritative_service_error_is_not_an_ambiguous_write():
    async def scenario():
        seen = []

        def handle(request):
            seen.append(request)
            return service_error(503)

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), max_retries=1
        ) as client:
            with pytest.raises(InternalServerError) as caught:
                await client.agents("agt").submit("hello", idempotency_key="retry-key")
        assert len(seen) == 2 and caught.value.request_id == "req_fixture"

    asyncio.run(scenario())


@pytest.mark.parametrize("body", [b"<html>rate limited</html>", b'{"error":', b'{"error":{"code":123,"message":[]}}'])
def test_error_keeps_http_evidence_when_body_is_not_a_service_envelope(body):
    async def scenario():
        headers = {"X-Request-ID": "req_gateway", "Retry-After": "12", "X-Gateway": "fixture"}

        def handle(_):
            return httpx.Response(429, headers=headers, content=body)

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), max_retries=0
        ) as client:
            with pytest.raises(RateLimitError) as caught:
                await client.health()
        error = caught.value
        assert (error.status_code, error.request_id, error.code) == (429, "req_gateway", "http_error")
        assert error.headers["X-Gateway"] == "fixture"
        assert error.headers["X-Request-ID"] == "req_gateway" and error.retry_after == "12"
        assert "fixture" not in repr(error)

    asyncio.run(scenario())


@pytest.mark.parametrize("streaming", [False, True])
def test_overlong_error_body_keeps_status_and_does_not_drain_stream(streaming):
    class OversizedBody(httpx.AsyncByteStream):
        closed = False

        async def __aiter__(self):
            yield b'{"error":{"message":"' + b"x" * (1024 * 1024)
            pytest.fail("The SDK should close the oversized reply without reading the rest")

        async def aclose(self):
            self.closed = True

    async def scenario():
        body = OversizedBody()
        headers = {"X-Request-ID": "req_proxy", "Retry-After": "Wed, 21 Oct 2026 07:28:00 GMT"}

        def handle(_):
            return httpx.Response(503, headers=headers, stream=body)

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), max_retries=0
        ) as client:
            with pytest.raises(InternalServerError) as caught:
                if streaming:
                    async with client.with_raw_response.threads("thr_fixture").stream():
                        pytest.fail("An HTTP error cannot yield a stream")
                else:
                    await client.health()
        assert body.closed
        error = caught.value
        assert (error.status_code, error.request_id, error.code) == (503, "req_proxy", "http_error")
        assert error.headers["x-request-id"] == "req_proxy"
        assert error.retry_after == headers["Retry-After"]

    asyncio.run(scenario())


def test_unreadable_error_body_does_not_replace_http_status_with_transport_error():
    class BrokenBody(httpx.AsyncByteStream):
        async def __aiter__(self):
            yield b'{"error":'
            raise httpx.ReadError("fixture proxy disconnected")

    async def scenario():
        def handle(_):
            return httpx.Response(502, headers={"X-Request-ID": "req_proxy"}, stream=BrokenBody())

        async with Client.public(
            "https://service.example", transport=httpx.MockTransport(handle), max_retries=0
        ) as client:
            with pytest.raises(InternalServerError) as caught:
                await client.health()
        assert (caught.value.status_code, caught.value.request_id) == (502, "req_proxy")
        assert caught.value.headers["X-Request-ID"] == "req_proxy"
        assert caught.value.retry_after is None

    asyncio.run(scenario())


def test_status_error_constructor_remains_compatible_without_headers():
    error = APIStatusError(400, code="invalid_argument", message="fixture", request_id="req_legacy", details={})
    assert not error.headers and error.retry_after is None
    assert (error.status_code, error.request_id, error.details) == (400, "req_legacy", {})
