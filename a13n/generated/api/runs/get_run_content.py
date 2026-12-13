from typing import Any
from urllib.parse import quote

import httpx

from ...models.content_summary import ContentSummary
from ...models.read_view import ReadView
from ...models.run_content import RunContent
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    content_id: str,
    *,
    view: ReadView | Omit = OMIT,
    offset: int | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    version: str | Omit | None = OMIT,
    query: str | Omit | None = OMIT,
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

    json_offset: int | Omit | None
    if isinstance(offset, Omit):
        json_offset = OMIT
    else:
        json_offset = offset
    params["offset"] = json_offset

    params["limit"] = limit

    json_version: str | Omit | None
    if isinstance(version, Omit):
        json_version = OMIT
    else:
        json_version = version
    params["version"] = json_version

    json_query: str | Omit | None
    if isinstance(query, Omit):
        json_query = OMIT
    else:
        json_query = query
    params["query"] = json_query

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/runs/{run_id}/contents/{content_id}".format(
            run_id=quote(str(run_id), safe=""),
            content_id=quote(str(content_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ContentSummary | RunContent | TextRead:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ContentSummary | RunContent | TextRead:
            from a13n._union import choose_union

            branch = choose_union(data, "ae2905a16e11")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = RunContent.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = ContentSummary.from_dict(data)

                return response_200_type_1
            if branch == 2:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_2 = TextRead.from_dict(data)

                return response_200_type_2
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
