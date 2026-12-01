from typing import Any

import httpx

from ...models.memory_kind import MemoryKind
from ...models.memory_page import MemoryPage
from ...types import OMIT, Omit


def build_request(
    *,
    label: list[str] | Omit | None = OMIT,
    kind: MemoryKind | Omit | None = OMIT,
    type_: str | Omit | None = OMIT,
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

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    elif isinstance(kind, MemoryKind):
        json_kind = str(kind)
    else:
        json_kind = kind
    params["kind"] = json_kind

    json_type_: str | Omit | None
    if isinstance(type_, Omit):
        json_type_ = OMIT
    else:
        json_type_ = type_
    params["type"] = json_type_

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
        "url": "/api/v1/memories",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryPage:
    if response.status_code == 200:
        response_200 = MemoryPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
