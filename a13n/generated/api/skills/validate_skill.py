from typing import Any

import httpx

from ...models.skill_manifest import SkillManifest
from ...models.skill_validate import SkillValidate
from ...types import OMIT, Omit


def build_request(
    *,
    body: SkillValidate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/skills/validate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SkillManifest:
    if response.status_code == 200:
        response_200 = SkillManifest.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
