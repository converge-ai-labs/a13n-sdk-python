from typing import Any
from urllib.parse import quote

import httpx

from ...models.invite_link_redeem import InviteLinkRedeem
from ...models.invite_link_redeem_result import InviteLinkRedeemResult


def build_request(
    link_id: str,
    *,
    body: InviteLinkRedeem,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/invite-links/{link_id}/redeem".format(
            link_id=quote(str(link_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> InviteLinkRedeemResult:
    if response.status_code == 200:
        response_200 = InviteLinkRedeemResult.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
