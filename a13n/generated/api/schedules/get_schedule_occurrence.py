from typing import Any, Literal
from urllib.parse import quote

import httpx

from ...models.occurrence import Occurrence
from ...types import OMIT, Omit


def build_request(
    schedule_id: str,
    occurrence_id: str,
    *,
    include: Literal["execution"] | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_include: Literal["execution"] | Omit | None
    if isinstance(include, Omit):
        json_include = OMIT
    else:
        json_include = include
    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/schedules/{schedule_id}/occurrences/{occurrence_id}".format(
            schedule_id=quote(str(schedule_id), safe=""),
            occurrence_id=quote(str(occurrence_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Occurrence:
    if response.status_code == 200:
        response_200 = Occurrence.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
