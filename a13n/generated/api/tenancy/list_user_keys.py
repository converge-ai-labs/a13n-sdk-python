from typing import Any

import httpx

from ...models.api_key_page import ApiKeyPage
from ...types import OMIT, Omit


def build_request(
    *,
    workspace_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_workspace_id: str | Omit | None
    if isinstance(workspace_id, Omit):
        json_workspace_id = OMIT
    else:
        json_workspace_id = workspace_id
    params["workspace_id"] = json_workspace_id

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
        "url": "/api/v1/users/me/keys",
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> ApiKeyPage:
    if response.status_code == 200:
        response_200 = ApiKeyPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
