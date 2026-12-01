from typing import Any
from urllib.parse import quote

import httpx

from ...models.read_run_item_content_field import ReadRunItemContentField
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    item_id: str,
    *,
    ordinal: int,
    field: ReadRunItemContentField | Omit = OMIT,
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

    params["ordinal"] = ordinal

    json_field: str | Omit = OMIT
    if not isinstance(field, Omit):
        json_field = str(field)

    params["field"] = json_field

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
        "url": "/api/v1/runs/{run_id}/items/{item_id}/content".format(
            run_id=quote(str(run_id), safe=""),
            item_id=quote(str(item_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> TextRead:
    if response.status_code == 200:
        response_200 = TextRead.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
