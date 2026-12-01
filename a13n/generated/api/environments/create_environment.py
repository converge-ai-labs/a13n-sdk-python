from typing import Any

import httpx

from ...models.environment_view import EnvironmentView
from ...models.external_target_create import ExternalTargetCreate
from ...models.inline_environment_create import InlineEnvironmentCreate
from ...models.managed_environment_create import ManagedEnvironmentCreate
from ...types import OMIT, Omit


def build_request(
    *,
    body: ExternalTargetCreate | InlineEnvironmentCreate | ManagedEnvironmentCreate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/environments",
    }

    if isinstance(body, ManagedEnvironmentCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, InlineEnvironmentCreate):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> EnvironmentView:
    if response.status_code == 201:
        response_201 = EnvironmentView.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
