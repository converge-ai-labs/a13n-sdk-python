from typing import Any

import httpx

from ...models.auth_configuration import AuthConfiguration


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/auth/configuration",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> AuthConfiguration:
    if response.status_code == 200:
        response_200 = AuthConfiguration.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
