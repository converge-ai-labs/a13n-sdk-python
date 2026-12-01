from typing import Any
from urllib.parse import quote

import httpx

from ...models.mcp_elicitation import McpElicitation
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/runs/{run_id}/mcp-inputs".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> list[McpElicitation]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = McpElicitation.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    raise ValueError("No parser for accepted status")
