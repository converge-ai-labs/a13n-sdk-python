from typing import Any

import httpx

from ...models.mcp_server_page import McpServerPage
from ...types import OMIT, Omit


def build_request(
    *,
    query: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_query: str | Omit | None
    if isinstance(query, Omit):
        json_query = OMIT
    else:
        json_query = query
    params["query"] = json_query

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
        "url": "/api/v1/mcp-servers",
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> McpServerPage:
    if response.status_code == 200:
        response_200 = McpServerPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
