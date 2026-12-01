from typing import Any
from urllib.parse import quote

import httpx

from ...models.workspace import Workspace
from ...models.workspace_create import WorkspaceCreate


def build_request(
    organization_id: str,
    *,
    body: WorkspaceCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{organization_id}/workspaces".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Workspace:
    if response.status_code == 201:
        response_201 = Workspace.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
