from typing import Any

import httpx

from ...models.trigger_page import TriggerPage
from ...types import OMIT, Omit


def build_request(
    *,
    connection_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_connection_id: str | Omit | None
    if isinstance(connection_id, Omit):
        json_connection_id = OMIT
    else:
        json_connection_id = connection_id
    params["connection_id"] = json_connection_id

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/connector-triggers",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> TriggerPage:
    if response.status_code == 200:
        response_200 = TriggerPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
