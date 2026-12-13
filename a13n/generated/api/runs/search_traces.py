import datetime
from typing import Any

import httpx

from ...models.search_traces_direction import SearchTracesDirection
from ...models.search_traces_order_by import SearchTracesOrderBy
from ...models.trace_search_page import TraceSearchPage
from ...types import OMIT, Omit


def build_request(
    *,
    session_id: str | Omit | None = OMIT,
    thread_id: str | Omit | None = OMIT,
    run_id: str | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    skill_available: str | Omit | None = OMIT,
    skill_accessed: str | Omit | None = OMIT,
    attribute: list[str] | Omit = OMIT,
    started_after: datetime.datetime,
    started_before: datetime.datetime,
    order_by: SearchTracesOrderBy | Omit = OMIT,
    direction: SearchTracesDirection | Omit = OMIT,
    min_duration_seconds: float | str | Omit | None = OMIT,
    max_duration_seconds: float | str | Omit | None = OMIT,
    min_cost_usd: float | str | Omit | None = OMIT,
    max_cost_usd: float | str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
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

    json_attribute: list[str] | Omit = OMIT
    if not isinstance(attribute, Omit):
        json_attribute = attribute

    params["attribute"] = json_attribute

    json_started_after = started_after.isoformat()
    params["started_after"] = json_started_after

    json_started_before = started_before.isoformat()
    params["started_before"] = json_started_before

    json_order_by: str | Omit = OMIT
    if not isinstance(order_by, Omit):
        json_order_by = str(order_by)

    params["order_by"] = json_order_by

    json_direction: str | Omit = OMIT
    if not isinstance(direction, Omit):
        json_direction = str(direction)

    params["direction"] = json_direction

    json_min_duration_seconds: float | str | Omit | None
    if isinstance(min_duration_seconds, Omit):
        json_min_duration_seconds = OMIT
    else:
        json_min_duration_seconds = min_duration_seconds
    params["min_duration_seconds"] = json_min_duration_seconds

    json_max_duration_seconds: float | str | Omit | None
    if isinstance(max_duration_seconds, Omit):
        json_max_duration_seconds = OMIT
    else:
        json_max_duration_seconds = max_duration_seconds
    params["max_duration_seconds"] = json_max_duration_seconds

    json_min_cost_usd: float | str | Omit | None
    if isinstance(min_cost_usd, Omit):
        json_min_cost_usd = OMIT
    else:
        json_min_cost_usd = min_cost_usd
    params["min_cost_usd"] = json_min_cost_usd

    json_max_cost_usd: float | str | Omit | None
    if isinstance(max_cost_usd, Omit):
        json_max_cost_usd = OMIT
    else:
        json_max_cost_usd = max_cost_usd
    params["max_cost_usd"] = json_max_cost_usd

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
        "url": "/api/v1/traces/search",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> TraceSearchPage:
    if response.status_code == 200:
        response_200 = TraceSearchPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
