from typing import Any
from urllib.parse import quote

import httpx

from ...models.mount_create import MountCreate
from ...models.mount_view import MountView
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    body: MountCreate,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/threads/{thread_id}/environments".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MountView:
    if response.status_code == 201:
        response_201 = MountView.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
