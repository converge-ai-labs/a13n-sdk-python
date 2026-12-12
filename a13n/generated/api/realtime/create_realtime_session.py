from typing import Any

import httpx

from ...models.realtime_session_create import RealtimeSessionCreate
from ...models.realtime_session_ticket import RealtimeSessionTicket
from ...types import OMIT, Omit


def build_request(
    *,
    body: RealtimeSessionCreate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/realtime/sessions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RealtimeSessionTicket:
    if response.status_code == 201:
        response_201 = RealtimeSessionTicket.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
