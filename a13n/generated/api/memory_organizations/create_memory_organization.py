from typing import Any

import httpx

from ...models.memory_organization import MemoryOrganization
from ...models.organization_request import OrganizationRequest
from ...types import OMIT, Omit


def build_request(
    *,
    body: OrganizationRequest,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/memory-organizations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> MemoryOrganization:
    if response.status_code == 202:
        response_202 = MemoryOrganization.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
