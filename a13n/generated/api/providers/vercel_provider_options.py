from typing import Any

import httpx

from ...models.vercel_options import VercelOptions
from ...models.vercel_options_request import VercelOptionsRequest
from ...types import OMIT, Omit


def build_request(
    *,
    body: VercelOptionsRequest,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/environment-provider-options/vercel",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> VercelOptions:
    if response.status_code == 200:
        response_200 = VercelOptions.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
