from typing import Any
from urllib.parse import quote

import httpx

from ...models.space_organization_status import SpaceOrganizationStatus
from ...types import OMIT, Omit


def build_request(
    space_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/memory-spaces/{space_id}/organizations".format(
            space_id=quote(str(space_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SpaceOrganizationStatus:
    if response.status_code == 202:
        response_202 = SpaceOrganizationStatus.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
