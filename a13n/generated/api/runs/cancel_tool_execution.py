from typing import Any
from urllib.parse import quote

import httpx

from ...models.execution_view import ExecutionView
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    execution_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/threads/{thread_id}/tool-executions/{execution_id}/cancel".format(
            thread_id=quote(str(thread_id), safe=""),
            execution_id=quote(str(execution_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ExecutionView:
    if response.status_code == 202:
        response_202 = ExecutionView.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
