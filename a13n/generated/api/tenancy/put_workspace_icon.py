from typing import Any
from urllib.parse import quote

import httpx

from ...._binary import file_chunks
from ...models.workspace import Workspace
from ...types import OMIT, File, Omit


def build_request(
    workspace_id: str,
    *,
    body: File,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{workspace_id}/icon".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    _kwargs["content"] = file_chunks(body.payload)
    headers["Content-Type"] = body.mime_type

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Workspace:
    if response.status_code == 200:
        response_200 = Workspace.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
