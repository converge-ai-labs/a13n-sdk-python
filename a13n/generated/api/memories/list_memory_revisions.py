from typing import Any
from urllib.parse import quote

import httpx

from ...models.memory_revision_page import MemoryRevisionPage
from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    *,
    path: str | Omit | None = OMIT,
    run_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_path: str | Omit | None
    if isinstance(path, Omit):
        json_path = OMIT
    else:
        json_path = path
    params["path"] = json_path

    json_run_id: str | Omit | None
    if isinstance(run_id, Omit):
        json_run_id = OMIT
    else:
        json_run_id = run_id
    params["run_id"] = json_run_id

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
        "url": "/api/v1/memories/{memory_id}/revisions".format(
            memory_id=quote(str(memory_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryRevisionPage:
    if response.status_code == 200:
        response_200 = MemoryRevisionPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
