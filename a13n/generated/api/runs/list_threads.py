from typing import Any

import httpx

from ...models.list_threads_origin_type_0_item import ListThreadsOriginType0Item
from ...models.read_view import ReadView
from ...models.thread_page import ThreadPage
from ...models.thread_summary_page import ThreadSummaryPage
from ...types import OMIT, Omit


def build_request(
    *,
    view: ReadView | Omit = OMIT,
    q: str | Omit | None = OMIT,
    event_target: bool | Omit = OMIT,
    session_id: str | Omit | None = OMIT,
    occurrence_id: str | Omit | None = OMIT,
    origin: list[ListThreadsOriginType0Item] | Omit | None = OMIT,
    origin_run_id: str | Omit | None = OMIT,
    text_query: str | Omit | None = OMIT,
    label: list[str] | Omit | None = OMIT,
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

    json_q: str | Omit | None
    if isinstance(q, Omit):
        json_q = OMIT
    else:
        json_q = q
    params["q"] = json_q

    params["event_target"] = event_target

    json_session_id: str | Omit | None
    if isinstance(session_id, Omit):
        json_session_id = OMIT
    else:
        json_session_id = session_id
    params["session_id"] = json_session_id

    json_occurrence_id: str | Omit | None
    if isinstance(occurrence_id, Omit):
        json_occurrence_id = OMIT
    else:
        json_occurrence_id = occurrence_id
    params["occurrence_id"] = json_occurrence_id

    json_origin: list[str] | Omit | None
    if isinstance(origin, Omit):
        json_origin = OMIT
    elif isinstance(origin, list):
        json_origin = []
        for origin_type_0_item_data in origin:
            origin_type_0_item = str(origin_type_0_item_data)
            json_origin.append(origin_type_0_item)

    else:
        json_origin = origin
    params["origin"] = json_origin

    json_origin_run_id: str | Omit | None
    if isinstance(origin_run_id, Omit):
        json_origin_run_id = OMIT
    else:
        json_origin_run_id = origin_run_id
    params["origin_run_id"] = json_origin_run_id

    json_text_query: str | Omit | None
    if isinstance(text_query, Omit):
        json_text_query = OMIT
    else:
        json_text_query = text_query
    params["text_query"] = json_text_query

    json_label: list[str] | Omit | None
    if isinstance(label, Omit):
        json_label = OMIT
    elif isinstance(label, list):
        json_label = label

    else:
        json_label = label
    params["label"] = json_label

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
        "url": "/api/v1/threads",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ThreadPage | ThreadSummaryPage:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ThreadPage | ThreadSummaryPage:
            from a13n._union import choose_union

            branch = choose_union(data, "06b0524ab12f")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = ThreadPage.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = ThreadSummaryPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
