from typing import Any
from urllib.parse import quote

import httpx

from ...models.environment_query import EnvironmentQuery
from ...models.local_result import LocalResult
from ...models.query_result import QueryResult
from ...types import OMIT, Omit


def build_request(
    environment_id: str,
    *,
    body: EnvironmentQuery,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/environments/{environment_id}/metrics/query".format(
            environment_id=quote(str(environment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> LocalResult | QueryResult:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> LocalResult | QueryResult:
            from a13n._union import choose_union

            branch = choose_union(data, "29a5585541cb")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = QueryResult.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = LocalResult.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
