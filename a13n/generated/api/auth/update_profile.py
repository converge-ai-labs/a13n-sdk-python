from typing import Any

import httpx

from ...models.profile import Profile
from ...models.profile_update import ProfileUpdate
from ...types import OMIT, Omit


def build_request(
    *,
    body: ProfileUpdate,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/users/me",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Profile:
    if response.status_code == 200:
        response_200 = Profile.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
