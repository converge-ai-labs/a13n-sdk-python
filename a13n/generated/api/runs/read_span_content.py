from typing import Any
from urllib.parse import quote

import httpx

from ...models.read_span_content_section import ReadSpanContentSection
from ...models.span_content_page import SpanContentPage
from ...types import OMIT, Omit


def build_request(
    trace_id: str,
    span_id: str,
    *,
    section: ReadSpanContentSection | Omit = OMIT,
    offset: int | Omit = OMIT,
    limit: int | Omit = OMIT,
    version: str | Omit | None = OMIT,
    query: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_section: str | Omit = OMIT
    if not isinstance(section, Omit):
        json_section = str(section)

    params["section"] = json_section

    params["offset"] = offset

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
        "url": "/api/v1/traces/{trace_id}/spans/{span_id}/content".format(
            trace_id=quote(str(trace_id), safe=""),
            span_id=quote(str(span_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SpanContentPage:
    if response.status_code == 200:
        response_200 = SpanContentPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
