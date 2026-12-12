from typing import Any

import httpx

from ...models.profile import Profile


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/users/me",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Profile:
    if response.status_code == 200:
        response_200 = Profile.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
