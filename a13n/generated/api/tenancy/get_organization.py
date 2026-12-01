from typing import Any
from urllib.parse import quote

import httpx

from ...models.organization import Organization


def build_request(
    organization_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{organization_id}".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Organization:
    if response.status_code == 200:
        response_200 = Organization.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
