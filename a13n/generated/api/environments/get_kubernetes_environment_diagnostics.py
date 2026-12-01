from typing import Any
from urllib.parse import quote

import httpx

from ...models.instance_diagnostics import InstanceDiagnostics
from ...types import OMIT, Omit


def build_request(
    environment_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/environments/{environment_id}/kubernetes/diagnostics".format(
            environment_id=quote(str(environment_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> InstanceDiagnostics:
    if response.status_code == 200:
        response_200 = InstanceDiagnostics.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
