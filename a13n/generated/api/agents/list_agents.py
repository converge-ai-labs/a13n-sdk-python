from typing import Any

import httpx

from ...models.agent_page import AgentPage
from ...models.agent_source import AgentSource
from ...models.preset_kind import PresetKind
from ...types import OMIT, Omit


def build_request(
    *,
    label: list[str] | Omit | None = OMIT,
    q: str | Omit | None = OMIT,
    archived: bool | Omit | None = OMIT,
    source: AgentSource | Omit | None = OMIT,
    preset_kind: PresetKind | Omit | None = OMIT,
    skill_id: str | Omit | None = OMIT,
    skill_revision_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_label: list[str] | Omit | None
    if isinstance(label, Omit):
        json_label = OMIT
    elif isinstance(label, list):
        json_label = label

    else:
        json_label = label
    params["label"] = json_label

    json_q: str | Omit | None
    if isinstance(q, Omit):
        json_q = OMIT
    else:
        json_q = q
    params["q"] = json_q

    json_archived: bool | Omit | None
    if isinstance(archived, Omit):
        json_archived = OMIT
    else:
        json_archived = archived
    params["archived"] = json_archived

    json_source: str | Omit | None
    if isinstance(source, Omit):
        json_source = OMIT
    elif isinstance(source, AgentSource):
        json_source = str(source)
    else:
        json_source = source
    params["source"] = json_source

    json_preset_kind: str | Omit | None
    if isinstance(preset_kind, Omit):
        json_preset_kind = OMIT
    elif isinstance(preset_kind, PresetKind):
        json_preset_kind = str(preset_kind)
    else:
        json_preset_kind = preset_kind
    params["preset_kind"] = json_preset_kind

    json_skill_id: str | Omit | None
    if isinstance(skill_id, Omit):
        json_skill_id = OMIT
    else:
        json_skill_id = skill_id
    params["skill_id"] = json_skill_id

    json_skill_revision_id: str | Omit | None
    if isinstance(skill_revision_id, Omit):
        json_skill_revision_id = OMIT
    else:
        json_skill_revision_id = skill_revision_id
    params["skill_revision_id"] = json_skill_revision_id

    params["limit"] = limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AgentPage:
    if response.status_code == 200:
        response_200 = AgentPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
