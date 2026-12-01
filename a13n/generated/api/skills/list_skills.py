from typing import Any

import httpx

from ...models.list_skills_source_type_0 import ListSkillsSourceType0
from ...models.skill_page import SkillPage
from ...types import OMIT, Omit


def build_request(
    *,
    label: list[str] | Omit | None = OMIT,
    q: str | Omit | None = OMIT,
    source: ListSkillsSourceType0 | Omit | None = OMIT,
    archived: bool | Omit | None = OMIT,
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

    json_source: str | Omit | None
    if isinstance(source, Omit):
        json_source = OMIT
    elif isinstance(source, ListSkillsSourceType0):
        json_source = str(source)
    else:
        json_source = source
    params["source"] = json_source

    json_archived: bool | Omit | None
    if isinstance(archived, Omit):
        json_archived = OMIT
    else:
        json_archived = archived
    params["archived"] = json_archived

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
        "url": "/api/v1/skills",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SkillPage:
    if response.status_code == 200:
        response_200 = SkillPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
