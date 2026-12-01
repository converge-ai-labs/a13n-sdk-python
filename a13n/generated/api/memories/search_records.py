from typing import Any
from urllib.parse import quote

import httpx

from ...models.memory_record_page import MemoryRecordPage
from ...models.memory_record_search import MemoryRecordSearch
from ...types import OMIT, Omit


def build_request(
    memory_id: str,
    *,
    body: MemoryRecordSearch,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/memories/{memory_id}/records/search".format(
            memory_id=quote(str(memory_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryRecordPage:
    if response.status_code == 200:
        response_200 = MemoryRecordPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
