import datetime
from typing import Any

import httpx

from ...models.run_usage_page import RunUsagePage
from ...types import OMIT, Omit


def build_request(
    *,
    run_id: str | Omit | None = OMIT,
    thread_id: str | Omit | None = OMIT,
    session_id: str | Omit | None = OMIT,
    ingested_after: datetime.datetime | Omit | None = OMIT,
    ingested_before: datetime.datetime | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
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

    json_thread_id: str | Omit | None
    if isinstance(thread_id, Omit):
        json_thread_id = OMIT
    else:
        json_thread_id = thread_id
    params["thread_id"] = json_thread_id

    json_session_id: str | Omit | None
    if isinstance(session_id, Omit):
        json_session_id = OMIT
    else:
        json_session_id = session_id
    params["session_id"] = json_session_id

    json_ingested_after: str | Omit | None
    if isinstance(ingested_after, Omit):
        json_ingested_after = OMIT
    elif isinstance(ingested_after, datetime.datetime):
        json_ingested_after = ingested_after.isoformat()
    else:
        json_ingested_after = ingested_after
    params["ingested_after"] = json_ingested_after

    json_ingested_before: str | Omit | None
    if isinstance(ingested_before, Omit):
        json_ingested_before = OMIT
    elif isinstance(ingested_before, datetime.datetime):
        json_ingested_before = ingested_before.isoformat()
    else:
        json_ingested_before = ingested_before
    params["ingested_before"] = json_ingested_before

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
        "url": "/api/v1/usage/runs",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RunUsagePage:
    if response.status_code == 200:
        response_200 = RunUsagePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
