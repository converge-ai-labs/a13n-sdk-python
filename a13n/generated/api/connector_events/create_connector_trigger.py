from typing import Any

import httpx

from ...models.connector_trigger import ConnectorTrigger
from ...models.trigger_create import TriggerCreate
from ...types import OMIT, Omit


def build_request(
    *,
    body: TriggerCreate,
    idempotency_key: str,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/connector-triggers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ConnectorTrigger:
    if response.status_code == 200:
        response_200 = ConnectorTrigger.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ConnectorTrigger.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
