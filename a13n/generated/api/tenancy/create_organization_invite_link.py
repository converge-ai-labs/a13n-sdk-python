from typing import Any
from urllib.parse import quote

import httpx

from ...models.invite_link_create import InviteLinkCreate
from ...models.invite_link_receipt import InviteLinkReceipt


def build_request(
    organization_id: str,
    *,
    body: InviteLinkCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{organization_id}/invite-links".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> InviteLinkReceipt:
    if response.status_code == 201:
        response_201 = InviteLinkReceipt.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
