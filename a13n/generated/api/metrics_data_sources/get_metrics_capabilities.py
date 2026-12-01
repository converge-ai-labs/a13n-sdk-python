from typing import Any

import httpx

from ...models.capabilities import Capabilities
from ...types import OMIT, Omit


def build_request(
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/metrics-data-sources/capabilities",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Capabilities:
    if response.status_code == 200:
        response_200 = Capabilities.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
