from typing import Any
from urllib.parse import quote

import httpx

from ...models.list_provider_types_kind import ListProviderTypesKind
from ...models.provider_type_page import ProviderTypePage
from ...types import OMIT, Omit


def build_request(
    kind: ListProviderTypesKind,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/provider-types/{kind}".format(
            kind=quote(str(kind), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ProviderTypePage:
    if response.status_code == 200:
        response_200 = ProviderTypePage.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
