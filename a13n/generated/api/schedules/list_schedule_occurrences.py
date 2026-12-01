import datetime
from typing import Any, Literal
from urllib.parse import quote

import httpx

from ...models.occurrence_page import OccurrencePage
from ...models.occurrence_status import OccurrenceStatus
from ...models.schedule_trigger import ScheduleTrigger
from ...types import OMIT, Omit


def build_request(
    schedule_id: str,
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    status: OccurrenceStatus | Omit | None = OMIT,
    trigger: ScheduleTrigger | Omit | None = OMIT,
    created_after: datetime.datetime | Omit | None = OMIT,
    created_before: datetime.datetime | Omit | None = OMIT,
    unfinished: bool | Omit | None = OMIT,
    include: Literal["execution"] | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_status: str | Omit | None
    if isinstance(status, Omit):
        json_status = OMIT
    elif isinstance(status, OccurrenceStatus):
        json_status = str(status)
    else:
        json_status = status
    params["status"] = json_status

    json_trigger: str | Omit | None
    if isinstance(trigger, Omit):
        json_trigger = OMIT
    elif isinstance(trigger, ScheduleTrigger):
        json_trigger = str(trigger)
    else:
        json_trigger = trigger
    params["trigger"] = json_trigger

    json_created_after: str | Omit | None
    if isinstance(created_after, Omit):
        json_created_after = OMIT
    elif isinstance(created_after, datetime.datetime):
        json_created_after = created_after.isoformat()
    else:
        json_created_after = created_after
    params["created_after"] = json_created_after

    json_created_before: str | Omit | None
    if isinstance(created_before, Omit):
        json_created_before = OMIT
    elif isinstance(created_before, datetime.datetime):
        json_created_before = created_before.isoformat()
    else:
        json_created_before = created_before
    params["created_before"] = json_created_before

    json_unfinished: bool | Omit | None
    if isinstance(unfinished, Omit):
        json_unfinished = OMIT
    else:
        json_unfinished = unfinished
    params["unfinished"] = json_unfinished

    json_include: Literal["execution"] | Omit | None
    if isinstance(include, Omit):
        json_include = OMIT
    else:
        json_include = include
    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/schedules/{schedule_id}/occurrences".format(
            schedule_id=quote(str(schedule_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> OccurrencePage:
    if response.status_code == 200:
        response_200 = OccurrencePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
