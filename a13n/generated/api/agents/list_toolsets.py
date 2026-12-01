from typing import Any

import httpx

from ...models.toolset_catalog import ToolsetCatalog
from ...types import OMIT, Omit


def build_request(
    *,
    connection_ids: list[str] | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_connection_ids: list[str] | Omit | None
    if isinstance(connection_ids, Omit):
        json_connection_ids = OMIT
    elif isinstance(connection_ids, list):
        json_connection_ids = connection_ids

    else:
        json_connection_ids = connection_ids
    params["connection_ids"] = json_connection_ids

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/toolsets",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ToolsetCatalog:
    if response.status_code == 200:
        response_200 = ToolsetCatalog.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
