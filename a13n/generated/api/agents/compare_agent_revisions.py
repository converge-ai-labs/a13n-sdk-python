from typing import Any
from urllib.parse import quote

import httpx

from ...models.compare_agent_revisions_section import CompareAgentRevisionsSection
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    agent_id: str,
    revision_id: str,
    *,
    base_revision_id: str,
    section: CompareAgentRevisionsSection | Omit = OMIT,
    offset: int | Omit = OMIT,
    limit: int | Omit = OMIT,
    version: str | Omit | None = OMIT,
    query: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["base_revision_id"] = base_revision_id

    json_section: str | Omit = OMIT
    if not isinstance(section, Omit):
        json_section = str(section)

    params["section"] = json_section

    params["offset"] = offset

    params["limit"] = limit

    json_version: str | Omit | None
    if isinstance(version, Omit):
        json_version = OMIT
    else:
        json_version = version
    params["version"] = json_version

    json_query: str | Omit | None
    if isinstance(query, Omit):
        json_query = OMIT
    else:
        json_query = query
    params["query"] = json_query

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/revisions/{revision_id}/compare".format(
            agent_id=quote(str(agent_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> TextRead:
    if response.status_code == 200:
        response_200 = TextRead.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
