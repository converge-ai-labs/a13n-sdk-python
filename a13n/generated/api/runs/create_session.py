from typing import Any

import httpx

from ...models.session import Session
from ...models.session_create import SessionCreate
from ...types import OMIT, Omit


def build_request(
    *,
    body: SessionCreate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/sessions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Session:
    if response.status_code == 201:
        response_201 = Session.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
