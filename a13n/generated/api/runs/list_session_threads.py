from typing import Any
from urllib.parse import quote

import httpx

from ...models.list_session_threads_origin_type_0_item import ListSessionThreadsOriginType0Item
from ...models.thread_navigation_page import ThreadNavigationPage
from ...types import OMIT, Omit


def build_request(
    session_id: str,
    *,
    origin: list[ListSessionThreadsOriginType0Item] | Omit | None = OMIT,
    thread_id: list[str] | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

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

    json_thread_id: list[str] | Omit | None
    if isinstance(thread_id, Omit):
        json_thread_id = OMIT
    elif isinstance(thread_id, list):
        json_thread_id = thread_id

    else:
        json_thread_id = thread_id
    params["thread_id"] = json_thread_id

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
        "url": "/api/v1/sessions/{session_id}/threads".format(
            session_id=quote(str(session_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ThreadNavigationPage:
    if response.status_code == 200:
        response_200 = ThreadNavigationPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
