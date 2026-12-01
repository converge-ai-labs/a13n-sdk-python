from typing import Any

import httpx

from ...models.credential_page import CredentialPage
from ...types import OMIT, Omit


def build_request(
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    app_id: str | Omit | None = OMIT,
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

    json_app_id: str | Omit | None
    if isinstance(app_id, Omit):
        json_app_id = OMIT
    else:
        json_app_id = app_id
    params["app_id"] = json_app_id

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/egress-credentials",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> CredentialPage:
    if response.status_code == 200:
        response_200 = CredentialPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
