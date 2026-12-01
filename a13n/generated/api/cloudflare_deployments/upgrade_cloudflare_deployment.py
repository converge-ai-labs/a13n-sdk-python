from typing import Any
from urllib.parse import quote

import httpx

from ...models.deployment import Deployment
from ...models.deployment_upgrade import DeploymentUpgrade
from ...types import OMIT, Omit


def build_request(
    deployment_id: str,
    *,
    body: DeploymentUpgrade,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudflare-deployments/{deployment_id}/upgrade".format(
            deployment_id=quote(str(deployment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Deployment:
    if response.status_code == 202:
        response_202 = Deployment.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
