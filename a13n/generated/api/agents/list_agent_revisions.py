from typing import Any
from urllib.parse import quote

import httpx

from ...models.agent_revision_page import AgentRevisionPage
from ...models.read_view import ReadView
from ...models.revision_summary_page import RevisionSummaryPage
from ...types import OMIT, Omit


def build_request(
    agent_id: str,
    *,
    view: ReadView | Omit = OMIT,
    limit: int | Omit | None = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_limit: int | Omit | None
    if isinstance(limit, Omit):
        json_limit = OMIT
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_cursor: str | Omit | None
    if isinstance(cursor, Omit):
        json_cursor = OMIT
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/revisions".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> AgentRevisionPage | RevisionSummaryPage:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> AgentRevisionPage | RevisionSummaryPage:
            from a13n._union import choose_union

            branch = choose_union(data, "2512665f0a07")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = AgentRevisionPage.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = RevisionSummaryPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
