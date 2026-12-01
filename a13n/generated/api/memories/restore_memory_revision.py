from typing import Any
from urllib.parse import quote

import httpx

from ...models.memory_file_state import MemoryFileState
from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    seq: int,
    *,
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
        "url": "/api/v1/memories/{memory_id}/revisions/{seq}/restore".format(
            memory_id=quote(str(memory_id), safe=""),
            seq=quote(str(seq), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryFileState:
    if response.status_code == 200:
        response_200 = MemoryFileState.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
