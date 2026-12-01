from typing import Any

import httpx

from ...models.realtime_availability import RealtimeAvailability
from ...types import OMIT, Omit


def build_request(
    *,
    agent_id: str,
    agent_revision_id: str | Omit | None = OMIT,
    thread_id: str | Omit | None = OMIT,
    fork_run_id: str | Omit | None = OMIT,
    model: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["agent_id"] = agent_id

    json_agent_revision_id: str | Omit | None
    if isinstance(agent_revision_id, Omit):
        json_agent_revision_id = OMIT
    else:
        json_agent_revision_id = agent_revision_id
    params["agent_revision_id"] = json_agent_revision_id

    json_thread_id: str | Omit | None
    if isinstance(thread_id, Omit):
        json_thread_id = OMIT
    else:
        json_thread_id = thread_id
    params["thread_id"] = json_thread_id

    json_fork_run_id: str | Omit | None
    if isinstance(fork_run_id, Omit):
        json_fork_run_id = OMIT
    else:
        json_fork_run_id = fork_run_id
    params["fork_run_id"] = json_fork_run_id

    json_model: str | Omit | None
    if isinstance(model, Omit):
        json_model = OMIT
    else:
        json_model = model
    params["model"] = json_model

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/realtime",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RealtimeAvailability:
    if response.status_code == 200:
        response_200 = RealtimeAvailability.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
