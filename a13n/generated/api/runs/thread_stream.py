from typing import Any, cast
from urllib.parse import quote

import httpx

from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    run: str | Omit | None = OMIT,
    position: str | Omit | None = OMIT,
    last_event_id: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if last_event_id is not None and not isinstance(last_event_id, Omit):
        headers["Last-Event-ID"] = last_event_id

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_run: str | Omit | None
    if isinstance(run, Omit):
        json_run = OMIT
    else:
        json_run = run
    params["run"] = json_run

    json_position: str | Omit | None
    if isinstance(position, Omit):
        json_position = OMIT
    else:
        json_position = position
    params["position"] = json_position

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/threads/{thread_id}/stream".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Any:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    raise ValueError("No parser for accepted status")
