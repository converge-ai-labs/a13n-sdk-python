from typing import Any
from urllib.parse import quote

import httpx

from ...models.model import Model
from ...models.model_duplicate import ModelDuplicate
from ...types import OMIT, Omit


def build_request(
    key: str,
    *,
    body: ModelDuplicate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/models/{key}/duplicate".format(
            key=quote(str(key), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Model:
    if response.status_code == 201:
        response_201 = Model.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
