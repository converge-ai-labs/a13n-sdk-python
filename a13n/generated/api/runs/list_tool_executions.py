from typing import Any
from urllib.parse import quote

import httpx

from ...models.execution_kind import ExecutionKind
from ...models.execution_page import ExecutionPage
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    run_id: str | Omit | None = OMIT,
    active: bool | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    kind: ExecutionKind | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_run_id: str | Omit | None
    if isinstance(run_id, Omit):
        json_run_id = OMIT
    else:
        json_run_id = run_id
    params["run_id"] = json_run_id

    json_active: bool | Omit | None
    if isinstance(active, Omit):
        json_active = OMIT
    else:
        json_active = active
    params["active"] = json_active

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    elif isinstance(kind, ExecutionKind):
        json_kind = str(kind)
    else:
        json_kind = kind
    params["kind"] = json_kind

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/threads/{thread_id}/tool-executions".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ExecutionPage:
    if response.status_code == 200:
        response_200 = ExecutionPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
