from typing import Any

import httpx

from ...models.budget_page import BudgetPage
from ...models.budget_scope import BudgetScope
from ...types import OMIT, Omit


def build_request(
    *,
    scope: BudgetScope | Omit | None = OMIT,
    agent_id: str | Omit | None = OMIT,
    principal_id: str | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    cursor: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_scope: str | Omit | None
    if isinstance(scope, Omit):
        json_scope = OMIT
    elif isinstance(scope, BudgetScope):
        json_scope = str(scope)
    else:
        json_scope = scope
    params["scope"] = json_scope

    json_agent_id: str | Omit | None
    if isinstance(agent_id, Omit):
        json_agent_id = OMIT
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_principal_id: str | Omit | None
    if isinstance(principal_id, Omit):
        json_principal_id = OMIT
    else:
        json_principal_id = principal_id
    params["principal_id"] = json_principal_id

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
        "url": "/api/v1/budgets",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> BudgetPage:
    if response.status_code == 200:
        response_200 = BudgetPage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
