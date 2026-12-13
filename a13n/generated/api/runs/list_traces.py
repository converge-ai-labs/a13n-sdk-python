import datetime
from typing import Any

import httpx

from ...models.list_traces_status_type_0 import ListTracesStatusType0
from ...models.read_view import ReadView
from ...models.span_page import SpanPage
from ...models.span_read_page import SpanReadPage
from ...types import OMIT, Omit


def build_request(
    *,
    session_id: str | Omit | None = OMIT,
    thread_id: str | Omit | None = OMIT,
    run_id: str | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    skill_available: str | Omit | None = OMIT,
    skill_accessed: str | Omit | None = OMIT,
    attribute: list[str] | Omit | None = OMIT,
    started_after: datetime.datetime | Omit | None = OMIT,
    started_before: datetime.datetime | Omit | None = OMIT,
    view: ReadView | Omit = OMIT,
    status: ListTracesStatusType0 | Omit | None = OMIT,
    kind: str | Omit | None = OMIT,
    tool_name: str | Omit | None = OMIT,
    limit: int | Omit | None = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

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

    json_run_id: str | Omit | None
    if isinstance(run_id, Omit):
        json_run_id = OMIT
    else:
        json_run_id = run_id
    params["run_id"] = json_run_id

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_skill_available: str | Omit | None
    if isinstance(skill_available, Omit):
        json_skill_available = OMIT
    else:
        json_skill_available = skill_available
    params["skill_available"] = json_skill_available

    json_skill_accessed: str | Omit | None
    if isinstance(skill_accessed, Omit):
        json_skill_accessed = OMIT
    else:
        json_skill_accessed = skill_accessed
    params["skill_accessed"] = json_skill_accessed

    json_attribute: list[str] | Omit | None
    if isinstance(attribute, Omit):
        json_attribute = OMIT
    elif isinstance(attribute, list):
        json_attribute = attribute

    else:
        json_attribute = attribute
    params["attribute"] = json_attribute

    json_started_after: str | Omit | None
    if isinstance(started_after, Omit):
        json_started_after = OMIT
    elif isinstance(started_after, datetime.datetime):
        json_started_after = started_after.isoformat()
    else:
        json_started_after = started_after
    params["started_after"] = json_started_after

    json_started_before: str | Omit | None
    if isinstance(started_before, Omit):
        json_started_before = OMIT
    elif isinstance(started_before, datetime.datetime):
        json_started_before = started_before.isoformat()
    else:
        json_started_before = started_before
    params["started_before"] = json_started_before

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_status: str | Omit | None
    if isinstance(status, Omit):
        json_status = OMIT
    elif isinstance(status, ListTracesStatusType0):
        json_status = str(status)
    else:
        json_status = status
    params["status"] = json_status

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    else:
        json_kind = kind
    params["kind"] = json_kind

    json_tool_name: str | Omit | None
    if isinstance(tool_name, Omit):
        json_tool_name = OMIT
    else:
        json_tool_name = tool_name
    params["tool_name"] = json_tool_name

    json_limit: int | Omit | None
    if isinstance(limit, Omit):
        json_limit = OMIT
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/traces",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SpanPage | SpanReadPage:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> SpanPage | SpanReadPage:
            from a13n._union import choose_union

            branch = choose_union(data, "d5c7af83eace")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = SpanPage.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = SpanReadPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
