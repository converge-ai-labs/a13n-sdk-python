"""Workspace-scoped Web providers use the complete generated resource API."""

import asyncio

import httpx
import pytest

from a13n import APIStatusError, Client
from a13n.generated import models as wire
from a13n.generated.types import OMIT


def test_provider_credential_omission_and_null_are_distinct() -> None:
    base = {"name": "web", "type_": "search"}
    omitted = wire.ProviderCreate(**base)
    cleared = wire.ProviderCreate(**base, credential=None)
    assert omitted.credential is OMIT
    assert "credential" not in omitted.to_dict()
    assert cleared.to_dict()["credential"] is None
    assert "private" not in repr(cleared)


def test_web_provider_navigation_is_workspace_scoped_and_preserves_pagination() -> None:
    async def scenario() -> None:
        visited: list[str] = []

        def handle(request: httpx.Request) -> httpx.Response:
            visited.append(str(request.url))
            return httpx.Response(200, json={"items": [], "next_cursor": None})

        async with Client("https://service.example", api_key="token", transport=httpx.MockTransport(handle)) as client:
            providers = client.providers.web
            assert not visited
            result = await providers.list()
            assert result.items == []
            assert "/api/v1/web-providers" in visited[0]
            assert "workspace_id=" not in visited[0]

    asyncio.run(scenario())


def test_provider_mutations_never_automatically_replay() -> None:
    async def scenario() -> None:
        requests: list[httpx.Request] = []

        def handle(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(
                412,
                json={
                    "error": {
                        "code": "precondition_failed",
                        "message": "stale",
                        "details": {"current_etag": "new"},
                        "request_id": "req_1",
                    }
                },
            )

        async with Client("https://service.example", api_key="token", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(APIStatusError) as error:
                await client.providers.web("prv_1").update(body=wire.ProviderUpdate(), if_match='"prv_1:1"')
            assert error.value.details["current_etag"] == "new"
            assert len(requests) == 1
            assert requests[0].headers["if-match"] == '"prv_1:1"'

    asyncio.run(scenario())
