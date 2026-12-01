from typing import Any
from urllib.parse import quote

import httpx

from ...models.workspace import Workspace


def build_request(
    workspace_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{workspace_id}".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Workspace:
    if response.status_code == 200:
        response_200 = Workspace.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
