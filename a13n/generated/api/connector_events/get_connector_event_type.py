from typing import Any
from urllib.parse import quote

import httpx

from ...models.event_type import EventType
from ...types import OMIT, Omit


def build_request(
    provider_id: str,
    app: str,
    event_type: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/connector-providers/{provider_id}/apps/{app}/event-types/{event_type}".format(
            provider_id=quote(str(provider_id), safe=""),
            app=quote(str(app), safe=""),
            event_type=quote(str(event_type), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> EventType:
    if response.status_code == 200:
        response_200 = EventType.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
