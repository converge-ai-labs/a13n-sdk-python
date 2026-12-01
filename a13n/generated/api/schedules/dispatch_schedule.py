from typing import Any
from urllib.parse import quote

import httpx

from ...models.occurrence import Occurrence
from ...models.schedule_command import ScheduleCommand
from ...types import OMIT, Omit


def build_request(
    schedule_id: str,
    *,
    body: ScheduleCommand,
    idempotency_key: str,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/schedules/{schedule_id}/dispatch".format(
            schedule_id=quote(str(schedule_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Occurrence:
    if response.status_code == 200:
        response_200 = Occurrence.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Occurrence.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
