from typing import Any

import httpx

from ...models.schedule_page import SchedulePage
from ...models.schedule_state import ScheduleState
from ...types import OMIT, Omit


def build_request(
    *,
    limit: int | Omit = OMIT,
    app_id: str | Omit | None = OMIT,
    cursor: str | Omit | None = OMIT,
    state: ScheduleState | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    principal_id: str | Omit | None = OMIT,
    label: list[str] | Omit = OMIT,
    q: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_app_id: str | Omit | None
    if isinstance(app_id, Omit):
        json_app_id = OMIT
    else:
        json_app_id = app_id
    params["app_id"] = json_app_id

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_state: str | Omit | None
    if isinstance(state, Omit):
        json_state = OMIT
    elif isinstance(state, ScheduleState):
        json_state = str(state)
    else:
        json_state = state
    params["state"] = json_state

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_principal_id: str | Omit | None
    if isinstance(principal_id, Omit):
        json_principal_id = OMIT
    else:
        json_principal_id = principal_id
    params["principal_id"] = json_principal_id

    json_label: list[str] | Omit = OMIT
    if not isinstance(label, Omit):
        json_label = label

    params["label"] = json_label

    json_q: str | Omit | None
    if isinstance(q, Omit):
        json_q = OMIT
    else:
        json_q = q
    params["q"] = json_q

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/schedules",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SchedulePage:
    if response.status_code == 200:
        response_200 = SchedulePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
