from typing import Any
from urllib.parse import quote

import httpx

from ...models.password_reset_receipt import PasswordResetReceipt


def build_request(
    organization_id: str,
    user_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{organization_id}/members/{user_id}/password-reset".format(
            organization_id=quote(str(organization_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> PasswordResetReceipt:
    if response.status_code == 200:
        response_200 = PasswordResetReceipt.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
