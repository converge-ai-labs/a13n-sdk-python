from typing import Any
from urllib.parse import quote

import httpx

from ...models.definitions import Definitions
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    provider_id: str,
    app: str,
    *,
    name: list[str],
    offset: int | Omit | None = OMIT,
    limit: int | Omit = OMIT,
    version: str | Omit | None = OMIT,
    query: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_name = name

    params["name"] = json_name

    json_offset: int | Omit | None
    if isinstance(offset, Omit):
        json_offset = OMIT
    else:
        json_offset = offset
    params["offset"] = json_offset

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
        "url": "/api/v1/connector-providers/{provider_id}/apps/{app}/actions/definitions".format(
            provider_id=quote(str(provider_id), safe=""),
            app=quote(str(app), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Definitions | TextRead:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> Definitions | TextRead:
            from a13n._union import choose_union

            branch = choose_union(data, "418502549259")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = Definitions.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = TextRead.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
