from typing import Any
from urllib.parse import quote

import httpx

from ...models.app_plugins import AppPlugins


def build_request(
    organization_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{organization_id}/app-plugins".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> AppPlugins:
    if response.status_code == 200:
        response_200 = AppPlugins.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
