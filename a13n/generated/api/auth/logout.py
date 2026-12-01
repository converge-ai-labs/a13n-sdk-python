from typing import Any, cast

import httpx

from ...models.logout_redirect import LogoutRedirect


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/auth/logout",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Any | LogoutRedirect:
    if response.status_code == 200:
        response_200 = LogoutRedirect.from_dict(response.json())

        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    raise ValueError("No parser for accepted status")
