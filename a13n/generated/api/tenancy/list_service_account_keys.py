from typing import Any
from urllib.parse import quote

import httpx

from ...models.api_key_page import ApiKeyPage
from ...types import OMIT, Omit


def build_request(
    workspace_id: str,
    account_id: str,
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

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
        "url": "/api/v1/workspaces/{workspace_id}/service-accounts/{account_id}/keys".format(
            workspace_id=quote(str(workspace_id), safe=""),
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> ApiKeyPage:
    if response.status_code == 200:
        response_200 = ApiKeyPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
