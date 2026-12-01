from typing import Any
from urllib.parse import quote

import httpx

from ...models.list_members_kind_type_0 import ListMembersKindType0
from ...models.member_page import MemberPage
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    kind: ListMembersKindType0 | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    elif isinstance(kind, ListMembersKindType0):
        json_kind = str(kind)
    else:
        json_kind = kind
    params["kind"] = json_kind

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
        "url": "/api/v1/organizations/{organization_id}/members".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> MemberPage:
    if response.status_code == 200:
        response_200 = MemberPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
