from typing import Any
from urllib.parse import quote

import httpx

from ...models.instant_query import InstantQuery
from ...models.query_result import QueryResult
from ...models.range_query import RangeQuery
from ...types import OMIT, Omit


def build_request(
    source_id: str,
    *,
    body: InstantQuery | RangeQuery,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/metrics-data-sources/{source_id}/query".format(
            source_id=quote(str(source_id), safe=""),
        ),
    }

    if isinstance(body, InstantQuery):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> QueryResult:
    if response.status_code == 200:
        response_200 = QueryResult.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
