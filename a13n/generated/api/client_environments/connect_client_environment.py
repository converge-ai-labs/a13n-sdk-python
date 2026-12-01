from typing import Any

import httpx

from ...models.connection_request import ConnectionRequest
from ...models.registered import Registered
from ...types import OMIT, Omit


def build_request(
    *,
    body: ConnectionRequest,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/client-environments/connect",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Registered:
    if response.status_code == 200:
        response_200 = Registered.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Registered.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
