from typing import Any
from urllib.parse import quote

import httpx

from ...models.service_account import ServiceAccount
from ...models.service_account_update import ServiceAccountUpdate
from ...types import OMIT, Omit


def build_request(
    workspace_id: str,
    account_id: str,
    *,
    body: ServiceAccountUpdate,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspaces/{workspace_id}/service-accounts/{account_id}".format(
            workspace_id=quote(str(workspace_id), safe=""),
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ServiceAccount:
    if response.status_code == 200:
        response_200 = ServiceAccount.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
