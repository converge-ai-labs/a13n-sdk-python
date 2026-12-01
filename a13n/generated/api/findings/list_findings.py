from typing import Any

import httpx

from ...models.assessment import Assessment
from ...models.category import Category
from ...models.finding_page import FindingPage
from ...models.severity import Severity
from ...types import OMIT, Omit


def build_request(
    *,
    agent_id: str | Omit | None = OMIT,
    category: Category | Omit | None = OMIT,
    severity: Severity | Omit | None = OMIT,
    assessment: Assessment | Omit | None = OMIT,
    closed: bool | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_category: str | Omit | None
    if isinstance(category, Omit):
        json_category = OMIT
    elif isinstance(category, Category):
        json_category = str(category)
    else:
        json_category = category
    params["category"] = json_category

    json_severity: str | Omit | None
    if isinstance(severity, Omit):
        json_severity = OMIT
    elif isinstance(severity, Severity):
        json_severity = str(severity)
    else:
        json_severity = severity
    params["severity"] = json_severity

    json_assessment: str | Omit | None
    if isinstance(assessment, Omit):
        json_assessment = OMIT
    elif isinstance(assessment, Assessment):
        json_assessment = str(assessment)
    else:
        json_assessment = assessment
    params["assessment"] = json_assessment

    json_closed: bool | Omit | None
    if isinstance(closed, Omit):
        json_closed = OMIT
    else:
        json_closed = closed
    params["closed"] = json_closed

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
        "url": "/api/v1/findings",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> FindingPage:
    if response.status_code == 200:
        response_200 = FindingPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
