from typing import Any, cast
from urllib.parse import quote

import httpx

from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    record_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/memories/{memory_id}/records/{record_id}".format(
            memory_id=quote(str(memory_id), safe=""),
            record_id=quote(str(record_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Any:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    raise ValueError("No parser for accepted status")
