from typing import Any
from urllib.parse import quote

import httpx

from ...models.logs import Logs
from ...types import OMIT, Omit


def build_request(
    environment_id: str,
    *,
    container: str | Omit | None = OMIT,
    previous: bool | Omit = OMIT,
    tail_lines: int | Omit = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_container: str | Omit | None
    if isinstance(container, Omit):
        json_container = OMIT
    else:
        json_container = container
    params["container"] = json_container

    params["previous"] = previous

    params["tail_lines"] = tail_lines

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/environments/{environment_id}/kubernetes/logs".format(
            environment_id=quote(str(environment_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Logs:
    if response.status_code == 200:
        response_200 = Logs.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
