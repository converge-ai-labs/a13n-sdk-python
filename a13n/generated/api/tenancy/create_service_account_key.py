from typing import Any
from urllib.parse import quote

import httpx

from ...models.issued_key import IssuedKey
from ...models.key_create import KeyCreate


def build_request(
    workspace_id: str,
    account_id: str,
    *,
    body: KeyCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{workspace_id}/service-accounts/{account_id}/keys".format(
            workspace_id=quote(str(workspace_id), safe=""),
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> IssuedKey:
    if response.status_code == 201:
        response_201 = IssuedKey.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
