from typing import Any
from urllib.parse import quote

import httpx

from ...models.candidate_replacement import CandidateReplacement
from ...types import OMIT, Omit


def build_request(
    organization_id: str,
    *,
    candidate_seq: int,
    target_seq: int,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["candidate_seq"] = candidate_seq

    params["target_seq"] = target_seq

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/memory-organizations/{organization_id}/candidate/replacement".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> CandidateReplacement:
    if response.status_code == 200:
        response_200 = CandidateReplacement.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
