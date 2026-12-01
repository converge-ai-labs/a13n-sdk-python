from typing import Any

import httpx

from ...models.issued_key import IssuedKey
from ...models.user_key_create import UserKeyCreate


def build_request(
    *,
    body: UserKeyCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/users/me/keys",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> IssuedKey:
    if response.status_code == 201:
        response_201 = IssuedKey.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
