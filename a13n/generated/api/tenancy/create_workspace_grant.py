from typing import Any
from urllib.parse import quote

import httpx

from ...models.grant_create import GrantCreate
from ...models.grant_view import GrantView


def build_request(
    workspace_id: str,
    *,
    body: GrantCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{workspace_id}/grants".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> GrantView:
    if response.status_code == 201:
        response_201 = GrantView.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
