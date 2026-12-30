"""Service 1.7 request, response, and v1.x compatibility regressions."""

import asyncio
import json
from copy import deepcopy
from datetime import datetime

import httpx
import pytest

from a13n import Client, UnexpectedResponseError, types
from a13n.generated.types import OMIT, Omit
from a13n.session_streaming import SessionThreadFrame
from tests.test_interaction import NOW, submitted
from tests.test_session_streaming import session_state
from tests.test_streaming import sse

ORIGIN = "https://service.example"
STORE_ID = "sstore_" + "0" * 32
STORE_PATH = f"/api/v1/secret-stores/{STORE_ID}"
CREDENTIAL_ID = "cred_fixture"
CREDENTIAL_PATH = f"/api/v1/egress-credentials/{CREDENTIAL_ID}"


def test_secret_store_lifecycle_and_cursor():
    store = {
        "config": {"region": "example"},
        "created_at": NOW,
        "created_by_id": "usr_1",
        "description": "",
        "enabled": True,
        "id": STORE_ID,
        "name": "Store",
        "organization_id": "org_1",
        "profile": "example",
        "type": "fixture",
        "updated_at": NOW,
        "updated_by_id": "usr_1",
        "version": 1,
        "workspace_id": "ws_1",
    }
    calls = iter(
        [
            (
                "GET",
                "/api/v1/secret-store-types",
                200,
                [
                    {
                        "type": "fixture",
                        "configuration_schema": {},
                        "credential_schema": {},
                        "requires_field": False,
                        "profiles": ["example"],
                    }
                ],
            ),
            ("POST", "/api/v1/secret-stores", 201, store),
            ("GET", "/api/v1/secret-stores?limit=1", 200, {"items": [store], "next_cursor": "page_2"}),
            ("GET", "/api/v1/secret-stores?limit=1&cursor=page_2", 200, {"items": [], "next_cursor": None}),
            ("GET", STORE_PATH, 200, store),
            ("PATCH", STORE_PATH, 200, {**store, "enabled": False, "version": 2}),
            ("POST", f"{STORE_PATH}/test", 204, None),
            ("DELETE", STORE_PATH, 204, None),
        ]
    )

    def handle(request):
        method, path, status, payload = next(calls)
        assert (request.method, request.url.raw_path.decode()) == (method, path)
        if method == "PATCH":
            assert request.headers["If-Match"] == f'"{STORE_ID}:1"'
            assert json.loads(request.content) == {"enabled": False}
        if method == "DELETE":
            assert request.headers["If-Match"] == f'"{STORE_ID}:2"'
        if status == 201:
            assert json.loads(request.content) == {"name": "Store", "type": "fixture", "profile": "example"}
        return httpx.Response(status) if status == 204 else httpx.Response(status, json=payload)

    async def scenario():
        async with Client(ORIGIN, "fixture", transport=httpx.MockTransport(handle)) as client:
            [store_type] = await client.secret_stores.list_types()
            assert isinstance(store_type, types.SecretStoreType)
            assert store_type.profiles == ["example"]
            created = await client.secret_stores.create(
                body=types.SecretStoreCreate(name="Store", type_="fixture", profile="example")
            )
            assert [row.id async for row in client.secret_stores.list(limit=1)] == [created.id]
            resource = client.secret_stores(created.id)
            current = await resource.get()
            assert current.config.to_dict() == {"region": "example"}
            updated = await resource.update(body=types.SecretStoreUpdate(enabled=False), if_match=current.etag)
            assert updated.enabled is False
            assert await resource.test() is None
            assert await resource.delete(if_match=updated.etag) is None

    asyncio.run(scenario())
    assert next(calls, None) is None


def test_egress_credential_create_rotate_and_refresh():
    old = {
        "allowed_hosts": ["registry.example"],
        "created_at": NOW,
        "created_by_id": "usr_1",
        "credential_version": 1,
        "description": "Registry token",
        "id": CREDENTIAL_ID,
        "name": "Registry",
        "organization_id": "org_1",
        "revoked_at": None,
        "state": "active",
        "updated_at": NOW,
        "updated_by_id": "usr_1",
        "version": 1,
        "workspace_id": "ws_1",
    }
    inline = {**old, "source": "inline", "secret_store_id": None}
    external = {**old, "source": "external", "secret_store_id": STORE_ID, "version": 2, "credential_version": 2}
    secret = {"key": "registry/token", "store_id": STORE_ID, "version": "current"}
    ref = types.ExternalSecretRef(key="registry/token", store_id=STORE_ID, version="current")
    body = types.CredentialCreate(["registry.example"], "Registry", "fixture-value", "Registry token")
    assert "fixture-value" not in repr(body)
    legacy = types.Credential(
        ["registry.example"],
        datetime.fromisoformat(NOW),
        "usr_1",
        1,
        "Registry token",
        CREDENTIAL_ID,
        "Registry",
        "org_1",
        None,
        types.CredentialState.ACTIVE,
        datetime.fromisoformat(NOW),
        "usr_1",
        1,
        "ws_1",
    )
    assert types.Credential.from_dict(old) == legacy
    assert legacy.source is types.CredentialSource.INLINE
    assert legacy.secret_store_id is None
    assert types.CredentialRotation("fixture-value").to_dict() == {"value": "fixture-value"}
    assert types.CredentialCreate(name="Registry", allowed_hosts=["registry.example"], secret_ref=ref).to_dict() == {
        "name": "Registry",
        "allowed_hosts": ["registry.example"],
        "secret_ref": secret,
    }
    assert types.CredentialRotation.from_dict({"secret_ref": secret}).secret_ref == ref
    calls = iter(
        [
            ("POST", CREDENTIAL_PATH.rsplit("/", 1)[0], 201, inline),
            ("PUT", f"{CREDENTIAL_PATH}/value", 202, external),
            ("POST", f"{CREDENTIAL_PATH}/refresh", 202, {**external, "version": 3, "credential_version": 3}),
        ]
    )

    def handle(request):
        method, path, status, payload = next(calls)
        assert (request.method, request.url.path) == (method, path)
        if path.endswith("/refresh"):
            assert request.content == b""
            assert "If-Match" not in request.headers
        elif method == "PUT":
            assert request.headers["If-Match"] == f'"{CREDENTIAL_ID}:1"'
            assert json.loads(request.content) == {"secret_ref": secret}
        else:
            assert json.loads(request.content) == {
                "name": "Registry",
                "allowed_hosts": ["registry.example"],
                "description": "Registry token",
                "value": "fixture-value",
            }
        return httpx.Response(status, json=payload)

    async def scenario():
        async with Client(ORIGIN, "fixture", transport=httpx.MockTransport(handle)) as client:
            credentials = client.environments.egress_credentials
            created = await credentials.create(body=body)
            assert created.source is types.CredentialSource.INLINE
            rotated = await credentials(created.id).value.replace(
                body=types.CredentialRotation(secret_ref=ref), if_match=created.etag
            )
            assert rotated.source is types.CredentialSource.EXTERNAL
            refreshed = await client.with_raw_response.environments.egress_credentials(rotated.id).refresh()
            assert refreshed.status_code == 202
            assert refreshed.parsed.credential_version == 3
            assert refreshed.parsed.secret_store_id == STORE_ID

    asyncio.run(scenario())
    assert next(calls, None) is None


def test_credential_sources_are_exclusive_and_not_nullable():
    ref = types.ExternalSecretRef(key="token", store_id=STORE_ID)
    for body in (
        types.CredentialCreate(name="Registry", allowed_hosts=["registry.example"]),
        types.CredentialRotation(secret_ref=Omit()),
        types.CredentialRotation(value="fixture-value", secret_ref=ref),
    ):
        with pytest.raises(ValueError, match="Exactly one"):
            body.to_dict()
    with pytest.raises(ValueError, match="cannot be null"):
        types.CredentialRotation.from_dict({"value": None}).to_dict()


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        (types.CredentialRotation("fixture"), {"value": "fixture"}),
        (
            types.CredentialCreate(["example.org"], "test", "fixture", "desc"),
            {"allowed_hosts": ["example.org"], "name": "test", "value": "fixture", "description": "desc"},
        ),
        (
            types.CredentialCreate(["example.org"], "test", "fixture"),
            {"allowed_hosts": ["example.org"], "name": "test", "value": "fixture"},
        ),
        (
            types.CredentialRotation(value=Omit(), secret_ref=types.ExternalSecretRef(key="token", store_id=STORE_ID)),
            {"secret_ref": {"key": "token", "store_id": STORE_ID}},
        ),
    ],
)
def test_credential_source_omission_survives_copy(body, expected):
    assert deepcopy(body).to_dict() == expected


def test_existing_run_options_serialize_through_agent_submit():
    assert types.RunOptions is types.RunOptionsOutput
    assert types.RunConfiguration is types.RunConfigurationOutput
    assert types.RunOptionsInput(types.RunConfigurationInput(["registry.example"])).to_dict() == {
        "configuration": {"allowed_hosts": ["registry.example"]}
    }
    assert types.RunConfigurationInput().private_network_access is OMIT
    assert types.RunConfigurationInput(private_network_access=None).to_dict() == {"private_network_access": None}
    options = types.RunOptionsInput(types.RunConfigurationInput(private_network_access=types.PrivateNetworkAccess.DENY))

    def handle(request):
        assert json.loads(request.content)["options"] == {"configuration": {"private_network_access": "deny"}}
        return httpx.Response(201, json=submitted())

    async def scenario():
        async with Client(ORIGIN, "fixture", transport=httpx.MockTransport(handle)) as client:
            await client.agents("agt_1").submit("hello", options=options)
            await client.agents("agt_1").submit("hello", thread="thr_1", options=options)

    asyncio.run(scenario())


@pytest.mark.parametrize("effective", ["allow_local", None])
def test_session_stream_validates_effective_and_echoed_configuration(effective):
    snapshot = session_state()
    snapshot["current_run"]["options"] = {"configuration": {"private_network_access": effective}}
    snapshot["entries"][0]["options"] = {
        "configuration": {"private_network_access": None},
        "environment": {"mode": "none"},
    }

    def handle(request):
        return httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=sse("thread", snapshot))

    async def scenario():
        async with Client.public(ORIGIN, transport=httpx.MockTransport(handle)) as client:
            async with client.sessions("ses_1").stream() as stream:
                if effective is None:
                    with pytest.raises(UnexpectedResponseError):
                        await anext(stream)
                    return
                frame = await anext(stream)
            assert isinstance(frame, SessionThreadFrame)
            effective_options = frame.data.current_run.options
            entry_options = frame.data.entries[0].options
            assert isinstance(effective_options, types.RunOptionsOutput)
            assert isinstance(effective_options.configuration, types.RunConfigurationOutput)
            assert effective_options.configuration.private_network_access is types.PrivateNetworkAccess.ALLOW_LOCAL
            assert isinstance(entry_options, types.RunOptionsOutput)
            assert isinstance(entry_options.configuration, types.RunConfigurationOutput)
            assert entry_options.configuration.private_network_access is None
            assert isinstance(entry_options.environment, types.NoPrimaryEnvironment)

    asyncio.run(scenario())
