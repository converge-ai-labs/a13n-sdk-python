"""Targeted regressions for the Service 0.19.0 wire contract."""

import asyncio
import json

import httpx
import pytest

from a13n import BadRequestError, Client, RateLimitError, UnprocessableEntityError, types
from a13n.generated.types import OMIT


@pytest.mark.parametrize(
    ("model", "field"),
    [
        (types.AgentUpdate, "description"),
        (types.ModelUpdate, "catalog_ref"),
        (types.ConnectionUpdate, "credential"),
        (types.EntryUpdate, "agent_revision_id"),
        (types.FindingUpdate, "assessment_note"),
    ],
)
def test_patch_omits_defaults_but_preserves_explicit_nulls(model, field):
    omitted = model()
    assert getattr(omitted, field) is OMIT
    assert omitted.to_dict() == model.from_dict({}).to_dict() == {}
    assert model(**{field: None}).to_dict() == model.from_dict({field: None}).to_dict() == {field: None}


def test_patch_serializes_omission_and_null_and_exposes_field_issues():
    expected_bodies = [{"name": "keep description"}, {"description": None}, {"name": ""}]
    wire_details = {"fields": [{"field": "body.name", "reason": "string_too_short"}]}

    def respond(request):
        assert request.method == "PATCH" and request.url.path == "/api/v1/agents/agt_1"
        assert request.headers["if-match"] == '"agt_1:1"'
        assert json.loads(request.content) == expected_bodies.pop(0)
        return httpx.Response(
            400,
            json={
                "error": {
                    "code": "invalid_argument",
                    "message": "Invalid Agent update",
                    "request_id": "req_patch",
                    "details": wire_details,
                }
            },
        )

    async def scenario():
        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            agent = client.agents("agt_1")
            for body in (
                types.AgentUpdate(name="keep description"),
                types.AgentUpdate(description=None),
                types.AgentUpdate(name=""),
            ):
                with pytest.raises(BadRequestError) as raised:
                    await agent.update(body=body, if_match='"agt_1:1"')
        error = raised.value
        assert not expected_bodies
        assert (error.status_code, error.code, error.request_id) == (400, types.ErrorCode.INVALID_ARGUMENT, "req_patch")
        assert error.reason is None and error.details == wire_details and error.field_issues == wire_details["fields"]
        assert "req_patch" in str(error) and "string_too_short" not in repr(error)

    asyncio.run(scenario())


def test_invalid_skill_policy_is_an_unprocessable_entity():
    def respond(_request):
        return httpx.Response(
            422,
            json={
                "error": {
                    "code": "invalid_skill_policy",
                    "message": "Invalid Skill policy",
                    "request_id": "req_policy",
                    "details": {"reason": "selection_limit"},
                }
            },
        )

    async def scenario():
        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            with pytest.raises(UnprocessableEntityError) as raised:
                await client.agents("agt_1").submit("hello")
        error = raised.value
        assert error.status_code == 422 and error.code == types.ErrorCode.INVALID_SKILL_POLICY
        assert error.reason == "selection_limit" and error.field_issues == []

    asyncio.run(scenario())


def test_non_replayable_gets_and_safe_repeat_post_use_service_policy():
    requests = []

    def respond(request):
        requests.append((request.method, request.url.path))
        return httpx.Response(429, headers={"retry-after": "0"})

    async def scenario():
        async with Client.public(
            "https://service.test", max_retries=1, transport=httpx.MockTransport(respond)
        ) as client:
            with pytest.raises(RateLimitError):
                await client.connections.callback.get(state="one-time-state", code="one-time-code")
            with pytest.raises(RateLimitError):
                async with client.threads("thr_1").stream():
                    pytest.fail("A rate-limited stream must not open")
            with pytest.raises(RateLimitError):
                async with client.with_raw_response.sessions("ses_1").stream():
                    pytest.fail("A rate-limited stream must not open")
            with pytest.raises(RateLimitError):
                await client.threads("thr_1").tool_executions("exe_1").cancel()
        cancel = ("POST", "/api/v1/threads/thr_1/tool-executions/exe_1/cancel")
        assert requests == [
            ("GET", "/api/v1/connections/callback"),
            ("GET", "/api/v1/threads/thr_1/stream"),
            ("GET", "/api/v1/sessions/ses_1/stream"),
            cancel,
            cancel,
        ]

    asyncio.run(scenario())


def test_cloudflare_deployments_page_preserves_availability_and_iterates_cursor():
    requests = []

    def respond(request):
        assert request.url.params["limit"] == "1"
        cursor = request.url.params.get("cursor")
        requests.append(cursor)
        if cursor == "unavailable":
            return httpx.Response(200, json={"available": False, "items": [], "next_cursor": None})
        now = "2026-11-27T12:00:00Z"
        deployment = dict(
            account_id="account_1",
            attempts=0,
            cancel_requested=False,
            cleanup={},
            created_at=now,
            due_at=now,
            endpoint=None,
            envd_update_available=False,
            envd_version=None,
            error=None,
            gateway_revision=1,
            id="dep_2" if cursor else "dep_1",
            in_flight=False,
            max_attempts=3,
            name="test",
            operation="create",
            provider_id=None,
            source_image="example/image:dev",
            stage="ready",
            status="ready",
            target_envd_version=None,
            target_fingerprint="fingerprint",
            target_gateway_revision=1,
            updated_at=now,
            upgrade_target=None,
            version=1,
            worker_name="worker_1",
            worker_update_available=False,
        )
        return httpx.Response(
            200,
            json={"available": True, "items": [deployment], "next_cursor": None if cursor else "older"},
        )

    async def scenario():
        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            resource = client.providers.cloudflare_deployments
            pages = resource.list(limit=1)
            assert not requests
            page = await pages
            assert isinstance(page, types.DeploymentList) and page.available and page.next_cursor == "older"
            assert [item.id async for item in pages if isinstance(item, types.Deployment)] == ["dep_1", "dep_2"]
            missing = await client.with_raw_response.providers.cloudflare_deployments.list(
                limit=1, cursor="unavailable"
            )
            assert not missing.parsed.available and missing.parsed.items == []
            assert requests == [None, None, "older", "unavailable"]

    asyncio.run(scenario())


def test_desktop_takeover_and_handback_use_the_control_etag():
    base = "/api/v1/environments/env_1/desktop-control"
    steps = [
        ("GET", base, None),
        ("POST", f"{base}/takeover", '"control_1:1"'),
        ("POST", f"{base}/handback", '"control_1:2"'),
    ]

    def respond(request):
        method, path, if_match = steps.pop(0)
        assert (request.method, request.url.path, request.headers.get("if-match")) == (method, path, if_match)
        version = 3 - len(steps)
        return httpx.Response(
            200,
            headers={"etag": f'"control_1:{version}"'},
            json={
                "id": "control_1",
                "version": version,
                "control": "human" if version == 2 else "agent",
                "controller_id": None,
                "controller_thread_id": None,
                "episode": 1,
                "expires_at": None,
                "failure": None,
                "generation": 1,
            },
        )

    async def scenario():
        async with Client.public("https://service.test", transport=httpx.MockTransport(respond)) as client:
            resource = client.with_raw_response.environments("env_1").desktop_control
            before = await resource.get()
            assert before.headers["etag"] == before.parsed.etag
            taken = await resource.takeover(body=types.DesktopTakeover(thread_id="thr_1"), if_match=before.parsed.etag)
            assert taken.headers["etag"] == taken.parsed.etag
            after = await resource.handback(if_match=taken.headers["etag"])
            assert after.headers["etag"] == after.parsed.etag == '"control_1:3"'
            assert not steps

    asyncio.run(scenario())
