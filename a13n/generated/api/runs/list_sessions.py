import datetime
from typing import Any

import httpx

from ...models.list_sessions_direction import ListSessionsDirection
from ...models.list_sessions_sort import ListSessionsSort
from ...models.read_view import ReadView
from ...models.run_status import RunStatus
from ...models.session_page import SessionPage
from ...models.session_summary_page import SessionSummaryPage
from ...models.trigger import Trigger
from ...types import OMIT, Omit


def build_request(
    *,
    view: ReadView | Omit = OMIT,
    title: str | Omit | None = OMIT,
    event_target: bool | Omit = OMIT,
    text_query: str | Omit | None = OMIT,
    q: str | Omit | None = OMIT,
    application: str | Omit | None = OMIT,
    app_id: str | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    status: list[RunStatus] | Omit = OMIT,
    trigger: list[Trigger] | Omit = OMIT,
    updated_after: datetime.datetime | Omit | None = OMIT,
    updated_before: datetime.datetime | Omit | None = OMIT,
    label: list[str] | Omit = OMIT,
    sort: ListSessionsSort | Omit = OMIT,
    direction: ListSessionsDirection | Omit = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_title: str | Omit | None
    if isinstance(title, Omit):
        json_title = OMIT
    else:
        json_title = title
    params["title"] = json_title

    params["event_target"] = event_target

    json_text_query: str | Omit | None
    if isinstance(text_query, Omit):
        json_text_query = OMIT
    else:
        json_text_query = text_query
    params["text_query"] = json_text_query

    json_q: str | Omit | None
    if isinstance(q, Omit):
        json_q = OMIT
    else:
        json_q = q
    params["q"] = json_q

    json_application: str | Omit | None
    if isinstance(application, Omit):
        json_application = OMIT
    else:
        json_application = application
    params["application"] = json_application

    json_app_id: str | Omit | None
    if isinstance(app_id, Omit):
        json_app_id = OMIT
    else:
        json_app_id = app_id
    params["app_id"] = json_app_id

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_status: list[str] | Omit = OMIT
    if not isinstance(status, Omit):
        json_status = []
        for status_item_data in status:
            status_item = str(status_item_data)
            json_status.append(status_item)

    params["status"] = json_status

    json_trigger: list[str] | Omit = OMIT
    if not isinstance(trigger, Omit):
        json_trigger = []
        for trigger_item_data in trigger:
            trigger_item = str(trigger_item_data)
            json_trigger.append(trigger_item)

    params["trigger"] = json_trigger

    json_updated_after: str | Omit | None
    if isinstance(updated_after, Omit):
        json_updated_after = OMIT
    elif isinstance(updated_after, datetime.datetime):
        json_updated_after = updated_after.isoformat()
    else:
        json_updated_after = updated_after
    params["updated_after"] = json_updated_after

    json_updated_before: str | Omit | None
    if isinstance(updated_before, Omit):
        json_updated_before = OMIT
    elif isinstance(updated_before, datetime.datetime):
        json_updated_before = updated_before.isoformat()
    else:
        json_updated_before = updated_before
    params["updated_before"] = json_updated_before

    json_label: list[str] | Omit = OMIT
    if not isinstance(label, Omit):
        json_label = label

    params["label"] = json_label

    json_sort: str | Omit = OMIT
    if not isinstance(sort, Omit):
        json_sort = str(sort)

    params["sort"] = json_sort

    json_direction: str | Omit = OMIT
    if not isinstance(direction, Omit):
        json_direction = str(direction)

    params["direction"] = json_direction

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
        "url": "/api/v1/sessions",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SessionPage | SessionSummaryPage:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> SessionPage | SessionSummaryPage:
            from a13n._union import choose_union

            branch = choose_union(data, "389f10fbbc5f")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = SessionPage.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = SessionSummaryPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
