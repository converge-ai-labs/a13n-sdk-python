from typing import Any

import httpx

from ...models.memory_space_page import MemorySpacePage
from ...types import OMIT, Omit


def build_request(
    *,
    label: list[str] | Omit | None = OMIT,
    enabled: bool | Omit | None = OMIT,
    app_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_label: list[str] | Omit | None
    if isinstance(label, Omit):
        json_label = OMIT
    elif isinstance(label, list):
        json_label = label

    else:
        json_label = label
    params["label"] = json_label

    json_enabled: bool | Omit | None
    if isinstance(enabled, Omit):
        json_enabled = OMIT
    else:
        json_enabled = enabled
    params["enabled"] = json_enabled

    json_app_id: str | Omit | None
    if isinstance(app_id, Omit):
        json_app_id = OMIT
    else:
        json_app_id = app_id
    params["app_id"] = json_app_id

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/memory-spaces",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemorySpacePage:
    if response.status_code == 200:
        response_200 = MemorySpacePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
