from typing import Any
from urllib.parse import quote

import httpx

from ...models.app_plugins import AppPlugins
from ...models.app_update import AppUpdate
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    app_id: str,
    *,
    body: AppUpdate,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/organizations/{organization_id}/app-plugins/{app_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AppPlugins:
    if response.status_code == 200:
        response_200 = AppPlugins.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
