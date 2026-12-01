from typing import Any
from urllib.parse import quote

import httpx

from ...models.app_resource import AppResource
from ...models.app_resource_read import AppResourceRead
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    app_id: str,
    *,
    body: AppResourceRead,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runs/{run_id}/apps/{app_id}/resources/read".format(
            run_id=quote(str(run_id), safe=""),
            app_id=quote(str(app_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AppResource:
    if response.status_code == 200:
        response_200 = AppResource.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
