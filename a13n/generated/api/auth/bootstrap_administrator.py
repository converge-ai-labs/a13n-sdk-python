from typing import Any

import httpx

from ...models.bootstrap_input import BootstrapInput
from ...models.login_output import LoginOutput


def build_request(
    *,
    body: BootstrapInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/auth/bootstrap",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> LoginOutput:
    if response.status_code == 200:
        response_200 = LoginOutput.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
