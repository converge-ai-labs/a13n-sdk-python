import datetime
from typing import Any

import httpx

from ...models.session_usage_page import SessionUsagePage
from ...types import OMIT, Omit


def build_request(
    *,
    start: datetime.datetime,
    end: datetime.datetime,
    principal_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    agent_id: str,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_start = start.isoformat()
    params["start"] = json_start

    json_end = end.isoformat()
    params["end"] = json_end

    json_principal_id: str | Omit | None
    if isinstance(principal_id, Omit):
        json_principal_id = OMIT
    else:
        json_principal_id = principal_id
    params["principal_id"] = json_principal_id

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params["agent_id"] = agent_id

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/usage/sessions",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SessionUsagePage:
    if response.status_code == 200:
        response_200 = SessionUsagePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
