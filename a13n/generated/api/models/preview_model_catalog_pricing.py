from typing import Any
from urllib.parse import quote

import httpx

from ...models.model_pricing import ModelPricing
from ...types import OMIT, Omit


def build_request(
    provider_id: str,
    *,
    model_name: str,
    model_api: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    params["model_name"] = model_name

    json_model_api: str | Omit | None
    if isinstance(model_api, Omit):
        json_model_api = OMIT
    else:
        json_model_api = model_api
    params["model_api"] = json_model_api

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/model-providers/{provider_id}/catalog-pricing".format(
            provider_id=quote(str(provider_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ModelPricing:
    if response.status_code == 200:
        response_200 = ModelPricing.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
