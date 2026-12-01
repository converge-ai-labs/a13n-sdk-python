from typing import Any
from urllib.parse import quote

import httpx

from ...models.session_binding_update import SessionBindingUpdate
from ...models.session_binding_view import SessionBindingView
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    environment_id: str,
    name: str,
    *,
    body: SessionBindingUpdate,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/threads/{thread_id}/session-bindings/{environment_id}/{name}".format(
            thread_id=quote(str(thread_id), safe=""),
            environment_id=quote(str(environment_id), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SessionBindingView:
    if response.status_code == 200:
        response_200 = SessionBindingView.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
