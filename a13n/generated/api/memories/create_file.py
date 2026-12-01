from typing import Any
from urllib.parse import quote

import httpx

from ...models.memory_file import MemoryFile
from ...models.memory_file_create import MemoryFileCreate
from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    *,
    body: MemoryFileCreate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/memories/{memory_id}/files".format(
            memory_id=quote(str(memory_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryFile:
    if response.status_code == 201:
        response_201 = MemoryFile.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
