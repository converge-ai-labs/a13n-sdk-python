import datetime
from typing import Any

import httpx

from ...models.list_runs_status_type_0 import ListRunsStatusType0
from ...models.run_page import RunPage
from ...types import OMIT, Omit


def build_request(
    *,
    text_query: str | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    session_id: str | Omit | None = OMIT,
    thread_id: str | Omit | None = OMIT,
    principal_id: str | Omit | None = OMIT,
    status: ListRunsStatusType0 | Omit | None = OMIT,
    created_after: datetime.datetime | Omit | None = OMIT,
    created_before: datetime.datetime | Omit | None = OMIT,
    sealed_after: datetime.datetime | Omit | None = OMIT,
    sealed_before: datetime.datetime | Omit | None = OMIT,
    agent_revision_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_text_query: str | Omit | None
    if isinstance(text_query, Omit):
        json_text_query = OMIT
    else:
        json_text_query = text_query
    params["text_query"] = json_text_query

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_session_id: str | Omit | None
    if isinstance(session_id, Omit):
        json_session_id = OMIT
    else:
        json_session_id = session_id
    params["session_id"] = json_session_id

    json_thread_id: str | Omit | None
    if isinstance(thread_id, Omit):
        json_thread_id = OMIT
    else:
        json_thread_id = thread_id
    params["thread_id"] = json_thread_id

    json_principal_id: str | Omit | None
    if isinstance(principal_id, Omit):
        json_principal_id = OMIT
    else:
        json_principal_id = principal_id
    params["principal_id"] = json_principal_id

    json_status: str | Omit | None
    if isinstance(status, Omit):
        json_status = OMIT
    elif isinstance(status, ListRunsStatusType0):
        json_status = str(status)
    else:
        json_status = status
    params["status"] = json_status

    json_created_after: str | Omit | None
    if isinstance(created_after, Omit):
        json_created_after = OMIT
    elif isinstance(created_after, datetime.datetime):
        json_created_after = created_after.isoformat()
    else:
        json_created_after = created_after
    params["created_after"] = json_created_after

    json_created_before: str | Omit | None
    if isinstance(created_before, Omit):
        json_created_before = OMIT
    elif isinstance(created_before, datetime.datetime):
        json_created_before = created_before.isoformat()
    else:
        json_created_before = created_before
    params["created_before"] = json_created_before

    json_sealed_after: str | Omit | None
    if isinstance(sealed_after, Omit):
        json_sealed_after = OMIT
    elif isinstance(sealed_after, datetime.datetime):
        json_sealed_after = sealed_after.isoformat()
    else:
        json_sealed_after = sealed_after
    params["sealed_after"] = json_sealed_after

    json_sealed_before: str | Omit | None
    if isinstance(sealed_before, Omit):
        json_sealed_before = OMIT
    elif isinstance(sealed_before, datetime.datetime):
        json_sealed_before = sealed_before.isoformat()
    else:
        json_sealed_before = sealed_before
    params["sealed_before"] = json_sealed_before

    json_agent_revision_id: str | Omit | None
    if isinstance(agent_revision_id, Omit):
        json_agent_revision_id = OMIT
    else:
        json_agent_revision_id = agent_revision_id
    params["agent_revision_id"] = json_agent_revision_id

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
        "url": "/api/v1/runs",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RunPage:
    if response.status_code == 200:
        response_200 = RunPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
