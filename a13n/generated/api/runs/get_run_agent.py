from typing import Any
from urllib.parse import quote

import httpx

from ...models.get_run_agent_part import GetRunAgentPart
from ...models.get_run_agent_section_type_0 import GetRunAgentSectionType0
from ...models.read_view import ReadView
from ...models.run_agent import RunAgent
from ...models.run_agent_summary import RunAgentSummary
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    *,
    view: ReadView | Omit = OMIT,
    section: GetRunAgentSectionType0 | Omit | None = OMIT,
    part: GetRunAgentPart | Omit = OMIT,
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

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_section: str | Omit | None
    if isinstance(section, Omit):
        json_section = OMIT
    elif isinstance(section, GetRunAgentSectionType0):
        json_section = str(section)
    else:
        json_section = section
    params["section"] = json_section

    json_part: str | Omit = OMIT
    if not isinstance(part, Omit):
        json_part = str(part)

    params["part"] = json_part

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
        "url": "/api/v1/runs/{run_id}/agent".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> RunAgent | RunAgentSummary | TextRead:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> RunAgent | RunAgentSummary | TextRead:
            from a13n._union import choose_union

            branch = choose_union(data, "13a89251618b")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = RunAgent.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = RunAgentSummary.from_dict(data)

                return response_200_type_1
            if branch == 2:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_2 = TextRead.from_dict(data)

                return response_200_type_2
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
