from typing import Any
from urllib.parse import quote

import httpx

from ...models.service_account_page import ServiceAccountPage
from ...types import OMIT, Omit


def build_request(
    workspace_id: str,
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
        "url": "/api/v1/workspaces/{workspace_id}/service-accounts".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> ServiceAccountPage:
    if response.status_code == 200:
        response_200 = ServiceAccountPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
