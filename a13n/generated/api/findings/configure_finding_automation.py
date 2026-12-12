from typing import Any

import httpx

from ...models.automation_config import AutomationConfig
from ...models.automation_policy import AutomationPolicy
from ...types import OMIT, Omit


def build_request(
    *,
    body: AutomationPolicy,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/finding-automation",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AutomationConfig:
    if response.status_code == 200:
        response_200 = AutomationConfig.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
