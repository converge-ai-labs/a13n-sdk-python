from typing import Any
from urllib.parse import quote

import httpx

from ...models.finding import Finding
from ...models.finding_update import FindingUpdate
from ...types import OMIT, Omit


def build_request(
    finding_id: str,
    *,
    body: FindingUpdate,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/findings/{finding_id}".format(
            finding_id=quote(str(finding_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Finding:
    if response.status_code == 200:
        response_200 = Finding.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
