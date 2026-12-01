from typing import Any
from urllib.parse import quote

import httpx

from ...models.pairing import Pairing
from ...models.recognition import Recognition


def build_request(
    pairing_id: str,
    *,
    body: Recognition,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/client-environments/pairings/{pairing_id}/recognize".format(
            pairing_id=quote(str(pairing_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Pairing:
    if response.status_code == 200:
        response_200 = Pairing.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
