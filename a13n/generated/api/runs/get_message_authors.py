from typing import Any
from urllib.parse import quote

import httpx

from ...models.message_authors import MessageAuthors
from ...types import OMIT, Omit


def build_request(
    session_id: str,
    *,
    entry_id: list[str],
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_entry_id = entry_id

    params["entry_id"] = json_entry_id

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sessions/{session_id}/message-authors".format(
            session_id=quote(str(session_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MessageAuthors:
    if response.status_code == 200:
        response_200 = MessageAuthors.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
