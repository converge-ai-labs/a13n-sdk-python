from typing import Any

import httpx

from ...models.asset_page import AssetPage
from ...models.list_assets_order import ListAssetsOrder
from ...models.list_assets_source_kind_type_0 import ListAssetsSourceKindType0
from ...models.list_assets_status import ListAssetsStatus
from ...types import OMIT, Omit


def build_request(
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    query: str | Omit | None = OMIT,
    created_by_id: str | Omit | None = OMIT,
    source_kind: ListAssetsSourceKindType0 | Omit | None = OMIT,
    status: ListAssetsStatus | Omit = OMIT,
    order: ListAssetsOrder | Omit = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_query: str | Omit | None
    if isinstance(query, Omit):
        json_query = OMIT
    else:
        json_query = query
    params["query"] = json_query

    json_created_by_id: str | Omit | None
    if isinstance(created_by_id, Omit):
        json_created_by_id = OMIT
    else:
        json_created_by_id = created_by_id
    params["created_by_id"] = json_created_by_id

    json_source_kind: str | Omit | None
    if isinstance(source_kind, Omit):
        json_source_kind = OMIT
    elif isinstance(source_kind, ListAssetsSourceKindType0):
        json_source_kind = str(source_kind)
    else:
        json_source_kind = source_kind
    params["source_kind"] = json_source_kind

    json_status: str | Omit = OMIT
    if not isinstance(status, Omit):
        json_status = str(status)

    params["status"] = json_status

    json_order: str | Omit = OMIT
    if not isinstance(order, Omit):
        json_order = str(order)

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/assets",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AssetPage:
    if response.status_code == 200:
        response_200 = AssetPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
