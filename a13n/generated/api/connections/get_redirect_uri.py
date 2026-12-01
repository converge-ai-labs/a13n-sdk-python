from typing import Any

import httpx

from ...models.o_auth_redirect import OAuthRedirect


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/connections/redirect-uri",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> OAuthRedirect:
    if response.status_code == 200:
        response_200 = OAuthRedirect.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
