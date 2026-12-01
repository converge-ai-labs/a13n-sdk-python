from typing import Any

import httpx

from ...models.session_profile import SessionProfile


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/auth/session",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> SessionProfile:
    if response.status_code == 200:
        response_200 = SessionProfile.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
