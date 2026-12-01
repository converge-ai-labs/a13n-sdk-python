from typing import Any
from urllib.parse import quote

import httpx

from ...models.builtin_skill_detail import BuiltinSkillDetail
from ...types import OMIT, Omit


def build_request(
    name: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/builtin-skills/{name}".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> BuiltinSkillDetail:
    if response.status_code == 200:
        response_200 = BuiltinSkillDetail.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
