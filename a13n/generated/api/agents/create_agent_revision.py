from typing import Any
from urllib.parse import quote

import httpx

from ...models.agent_revision import AgentRevision
from ...models.agent_revision_create import AgentRevisionCreate
from ...types import OMIT, Omit


def build_request(
    agent_id: str,
    *,
    body: AgentRevisionCreate,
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
        "url": "/api/v1/agents/{agent_id}/revisions".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AgentRevision:
    if response.status_code == 200:
        response_200 = AgentRevision.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = AgentRevision.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
