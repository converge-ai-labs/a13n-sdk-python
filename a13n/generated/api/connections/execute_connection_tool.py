from typing import Any
from urllib.parse import quote

import httpx

from ...models.direct_arguments import DirectArguments
from ...models.direct_result import DirectResult
from ...types import OMIT, Omit


def build_request(
    connection_id: str,
    tool_name: str,
    *,
    body: DirectArguments,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/connections/{connection_id}/tools/{tool_name}/execute".format(
            connection_id=quote(str(connection_id), safe=""),
            tool_name=quote(str(tool_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> DirectResult:
    if response.status_code == 200:
        response_200 = DirectResult.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
