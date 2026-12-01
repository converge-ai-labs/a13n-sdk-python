from typing import Any
from urllib.parse import quote

import httpx

from ...models.invitation_create import InvitationCreate
from ...models.invitation_receipt import InvitationReceipt


def build_request(
    workspace_id: str,
    *,
    body: InvitationCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{workspace_id}/invitations".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> InvitationReceipt:
    if response.status_code == 201:
        response_201 = InvitationReceipt.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
