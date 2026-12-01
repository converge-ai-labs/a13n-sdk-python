from typing import Any, cast
from urllib.parse import quote

import httpx


def build_request(
    organization_id: str,
    grant_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/organizations/{organization_id}/grants/{grant_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            grant_id=quote(str(grant_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Any:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    raise ValueError("No parser for accepted status")
