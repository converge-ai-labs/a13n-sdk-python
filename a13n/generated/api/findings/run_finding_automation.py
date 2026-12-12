from typing import Any

import httpx

from ...models.automation_dispatch import AutomationDispatch
from ...types import OMIT, Omit


def build_request(
    *,
    idempotency_key: str,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/finding-automation/run",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AutomationDispatch:
    if response.status_code == 200:
        response_200 = AutomationDispatch.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
