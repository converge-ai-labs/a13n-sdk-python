from typing import Any
from urllib.parse import quote

import httpx

from ...models.list_thread_runs_direction import ListThreadRunsDirection
from ...models.list_thread_runs_sort_type_0 import ListThreadRunsSortType0
from ...models.thread_run_page import ThreadRunPage
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    anchor: str | Omit | None = OMIT,
    sort: ListThreadRunsSortType0 | Omit | None = OMIT,
    direction: ListThreadRunsDirection | Omit = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_anchor: str | Omit | None
    if isinstance(anchor, Omit):
        json_anchor = OMIT
    else:
        json_anchor = anchor
    params["anchor"] = json_anchor

    json_sort: str | Omit | None
    if isinstance(sort, Omit):
        json_sort = OMIT
    elif isinstance(sort, ListThreadRunsSortType0):
        json_sort = str(sort)
    else:
        json_sort = sort
    params["sort"] = json_sort

    json_direction: str | Omit = OMIT
    if not isinstance(direction, Omit):
        json_direction = str(direction)

    params["direction"] = json_direction

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/threads/{thread_id}/runs".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ThreadRunPage:
    if response.status_code == 200:
        response_200 = ThreadRunPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
