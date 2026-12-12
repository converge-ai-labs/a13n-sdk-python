from typing import Any
from urllib.parse import quote

import httpx

from ...models.app_plugins import AppPlugins
from ...models.app_theme_update import AppThemeUpdate
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    body: AppThemeUpdate,
    if_match: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/organizations/{organization_id}/app-plugins".format(
            organization_id=quote(str(organization_id), safe=""),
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
