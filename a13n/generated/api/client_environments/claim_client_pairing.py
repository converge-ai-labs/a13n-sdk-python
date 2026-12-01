from typing import Any
from urllib.parse import quote

import httpx

from ...models.claim_result import ClaimResult
from ...models.device_claim import DeviceClaim


def build_request(
    pairing_id: str,
    *,
    body: DeviceClaim,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/client-environments/pairings/{pairing_id}/claim".format(
            pairing_id=quote(str(pairing_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ClaimResult:
    if response.status_code == 200:
        response_200 = ClaimResult.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
