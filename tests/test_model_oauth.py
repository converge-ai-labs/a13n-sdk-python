"""Provider authorization uses generated operations, not a second client auth flow."""

import asyncio

import httpx
import pytest

from a13n import APIStatusError, Client
from a13n.generated import models as wire

STATUS = {
    "provider_id": "mpr_1",
    "state": "disconnected",
    "subject": None,
    "client_id": None,
    "email": None,
    "expires_at": None,
    "pending": False,
    "message": None,
}


def test_hosted_authorization_denial_is_service_owned_and_not_replayed() -> None:
    async def scenario() -> None:
        seen: list[httpx.Request] = []

        def handle(request: httpx.Request) -> httpx.Response:
            seen.append(request)
            return httpx.Response(
                403,
                json={
                    "error": {
                        "code": "forbidden",
                        "message": "An unconfined login session is required",
                        "details": {},
                        "request_id": "req_denied",
                    }
                },
            )

        async with Client(
            "https://service.example", api_key="fixture-key", transport=httpx.MockTransport(handle)
        ) as client:
            with pytest.raises(APIStatusError) as error:
                await client.providers.models("mpr_1").authorize(body=wire.ProviderAuthorizationRequest())
            assert error.value.status_code == 403 and error.value.code == "forbidden"
        assert len(seen) == 1  # No fallback login, callback origin rewrite or mutation replay.

    asyncio.run(scenario())
