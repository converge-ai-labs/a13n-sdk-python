from typing import Any
from urllib.parse import quote

import httpx

from ...models.connection_access import ConnectionAccess
from ...models.connection_access_update import ConnectionAccessUpdate


def build_request(
    workspace_id: str,
    account_id: str,
    connection_id: str,
    *,
    body: ConnectionAccessUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{workspace_id}/service-accounts/{account_id}/connections/{connection_id}".format(
            workspace_id=quote(str(workspace_id), safe=""),
            account_id=quote(str(account_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ConnectionAccess:
    if response.status_code == 200:
        response_200 = ConnectionAccess.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
