import datetime
from typing import Any

import httpx

from ...models.run_summary import RunSummary
from ...types import OMIT, Omit


def build_request(
    *,
    sealed_after: datetime.datetime,
    sealed_before: datetime.datetime | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    agent_revision_id: str | Omit | None = OMIT,
    session_ids: list[str] | Omit = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_sealed_after = sealed_after.isoformat()
    params["sealed_after"] = json_sealed_after

    json_sealed_before: str | Omit | None
    if isinstance(sealed_before, Omit):
        json_sealed_before = OMIT
    elif isinstance(sealed_before, datetime.datetime):
        json_sealed_before = sealed_before.isoformat()
    else:
        json_sealed_before = sealed_before
    params["sealed_before"] = json_sealed_before

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_agent_revision_id: str | Omit | None
    if isinstance(agent_revision_id, Omit):
        json_agent_revision_id = OMIT
    else:
        json_agent_revision_id = agent_revision_id
    params["agent_revision_id"] = json_agent_revision_id

    json_session_ids: list[str] | Omit = OMIT
    if not isinstance(session_ids, Omit):
        json_session_ids = session_ids

    params["session_ids"] = json_session_ids

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/runs/summary",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RunSummary:
    if response.status_code == 200:
        response_200 = RunSummary.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
