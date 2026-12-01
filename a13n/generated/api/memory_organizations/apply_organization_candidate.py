from typing import Any
from urllib.parse import quote

import httpx

from ...models.candidate_apply import CandidateApply
from ...models.organization_candidate import OrganizationCandidate
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    body: CandidateApply,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/memory-organizations/{organization_id}/candidate/apply".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> OrganizationCandidate:
    if response.status_code == 200:
        response_200 = OrganizationCandidate.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
