from typing import Any
from urllib.parse import quote

import httpx

from ...models.grant_update import GrantUpdate
from ...models.grant_view import GrantView


def build_request(
    organization_id: str,
    grant_id: str,
    *,
    body: GrantUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/organizations/{organization_id}/grants/{grant_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            grant_id=quote(str(grant_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> GrantView:
    if response.status_code == 200:
        response_200 = GrantView.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
