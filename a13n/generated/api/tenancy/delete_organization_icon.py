from typing import Any
from urllib.parse import quote

import httpx

from ...models.organization import Organization
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/organizations/{organization_id}/icon".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Organization:
    if response.status_code == 200:
        response_200 = Organization.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
