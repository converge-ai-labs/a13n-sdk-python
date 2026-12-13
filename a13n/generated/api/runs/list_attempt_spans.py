from typing import Any
from urllib.parse import quote

import httpx

from ...models.list_attempt_spans_status_type_0 import ListAttemptSpansStatusType0
from ...models.read_view import ReadView
from ...models.span_page import SpanPage
from ...models.span_read_page import SpanReadPage
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    attempt_id: str,
    *,
    view: ReadView | Omit = OMIT,
    status: ListAttemptSpansStatusType0 | Omit | None = OMIT,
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

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_status: str | Omit | None
    if isinstance(status, Omit):
        json_status = OMIT
    elif isinstance(status, ListAttemptSpansStatusType0):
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
        "url": "/api/v1/runs/{run_id}/attempts/{attempt_id}/trace".format(
            run_id=quote(str(run_id), safe=""),
            attempt_id=quote(str(attempt_id), safe=""),
        ),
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
