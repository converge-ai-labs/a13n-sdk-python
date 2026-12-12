from typing import Any
from urllib.parse import quote

import httpx

from ...models.geometry_change import GeometryChange
from ...models.geometry_result import GeometryResult
from ...types import OMIT, Omit


def build_request(
    browser_id: str,
    *,
    body: GeometryChange,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/browsers/{browser_id}/geometry".format(
            browser_id=quote(str(browser_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> GeometryResult:
    if response.status_code == 200:
        response_200 = GeometryResult.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
