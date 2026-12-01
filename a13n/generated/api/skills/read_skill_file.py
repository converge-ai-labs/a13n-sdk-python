from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx

from ...types import OMIT, File, Omit


def build_request(
    skill_id: str,
    revision_id: str,
    path: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/skills/{skill_id}/revisions/{revision_id}/files/{path}".format(
            skill_id=quote(str(skill_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
            path=quote(str(path), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    raise ValueError("No parser for accepted status")
