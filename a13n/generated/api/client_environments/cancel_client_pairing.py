from typing import Any
from urllib.parse import quote

import httpx

from ...models.pairing import Pairing
from ...types import OMIT, Omit


def build_request(
    pairing_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/client-environments/pairings/{pairing_id}/cancel".format(
            pairing_id=quote(str(pairing_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Pairing:
    if response.status_code == 200:
        response_200 = Pairing.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
