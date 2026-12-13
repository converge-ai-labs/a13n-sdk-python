from typing import Any
from urllib.parse import quote

import httpx

from ...models.entry_kind import EntryKind
from ...models.entry_page import EntryPage
from ...models.entry_status import EntryStatus
from ...models.entry_summary_page import EntrySummaryPage
from ...models.read_view import ReadView
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    status: list[EntryStatus] | Omit | None = OMIT,
    view: ReadView | Omit = OMIT,
    kind: EntryKind | Omit | None = OMIT,
    limit: int | Omit | None = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_status: list[str] | Omit | None
    if isinstance(status, Omit):
        json_status = OMIT
    elif isinstance(status, list):
        json_status = []
        for status_type_0_item_data in status:
            status_type_0_item = str(status_type_0_item_data)
            json_status.append(status_type_0_item)

    else:
        json_status = status
    params["status"] = json_status

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    elif isinstance(kind, EntryKind):
        json_kind = str(kind)
    else:
        json_kind = kind
    params["kind"] = json_kind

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
        "url": "/api/v1/threads/{thread_id}/inbox".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> EntryPage | EntrySummaryPage:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> EntryPage | EntrySummaryPage:
            from a13n._union import choose_union

            branch = choose_union(data, "e7202997a2dd")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = EntryPage.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = EntrySummaryPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
