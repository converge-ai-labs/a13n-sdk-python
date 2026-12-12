from typing import Any
from urllib.parse import quote

import httpx

from ...models.invite_link_page import InviteLinkPage
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{organization_id}/invite-links".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> InviteLinkPage:
    if response.status_code == 200:
        response_200 = InviteLinkPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
