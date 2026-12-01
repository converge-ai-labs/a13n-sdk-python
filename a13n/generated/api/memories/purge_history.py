from typing import Any
from urllib.parse import quote

import httpx

from ...models.history_purge import HistoryPurge
from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    *,
    path: str,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/memories/{memory_id}/revisions".format(
            memory_id=quote(str(memory_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> HistoryPurge:
    if response.status_code == 200:
        response_200 = HistoryPurge.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
