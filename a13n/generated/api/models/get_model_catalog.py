from typing import Any

import httpx

from ...models.get_model_catalog_section_type_0 import GetModelCatalogSectionType0
from ...models.model_catalog import ModelCatalog
from ...models.model_catalog_page import ModelCatalogPage
from ...models.read_view import ReadView
from ...models.text_read import TextRead
from ...types import OMIT, Omit


def build_request(
    *,
    provider: str | Omit | None = OMIT,
    model: str | Omit | None = OMIT,
    view: ReadView | Omit = OMIT,
    query: str | Omit | None = OMIT,
    capability: str | Omit | None = OMIT,
    limit: int | Omit | None = OMIT,
    cursor: str | Omit | None = OMIT,
    section: GetModelCatalogSectionType0 | Omit | None = OMIT,
    offset: int | Omit = OMIT,
    text_limit: int | Omit = OMIT,
    version: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_provider: str | Omit | None
    if isinstance(provider, Omit):
        json_provider = OMIT
    else:
        json_provider = provider
    params["provider"] = json_provider

    json_model: str | Omit | None
    if isinstance(model, Omit):
        json_model = OMIT
    else:
        json_model = model
    params["model"] = json_model

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_query: str | Omit | None
    if isinstance(query, Omit):
        json_query = OMIT
    else:
        json_query = query
    params["query"] = json_query

    json_capability: str | Omit | None
    if isinstance(capability, Omit):
        json_capability = OMIT
    else:
        json_capability = capability
    params["capability"] = json_capability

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

    json_section: str | Omit | None
    if isinstance(section, Omit):
        json_section = OMIT
    elif isinstance(section, GetModelCatalogSectionType0):
        json_section = str(section)
    else:
        json_section = section
    params["section"] = json_section

    params["offset"] = offset

    params["text_limit"] = text_limit

    json_version: str | Omit | None
    if isinstance(version, Omit):
        json_version = OMIT
    else:
        json_version = version
    params["version"] = json_version

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/model-catalog",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ModelCatalog | ModelCatalogPage | TextRead:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ModelCatalog | ModelCatalogPage | TextRead:
            from a13n._union import choose_union

            branch = choose_union(data, "489e8237f968")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = ModelCatalog.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = ModelCatalogPage.from_dict(data)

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
