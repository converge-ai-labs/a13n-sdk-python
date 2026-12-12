from typing import Any
from urllib.parse import quote

import httpx

from ...models.skill_revision import SkillRevision
from ...models.skill_revision_create import SkillRevisionCreate
from ...types import OMIT, Omit


def build_request(
    skill_id: str,
    *,
    body: SkillRevisionCreate,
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
        "url": "/api/v1/skills/{skill_id}/revisions".format(
            skill_id=quote(str(skill_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SkillRevision:
    if response.status_code == 200:
        response_200 = SkillRevision.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SkillRevision.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
