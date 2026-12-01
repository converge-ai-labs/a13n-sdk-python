from typing import Any
from urllib.parse import quote

import httpx

from ...models.template import Template
from ...models.template_duplicate import TemplateDuplicate
from ...types import OMIT, Omit


def build_request(
    template_id: str,
    *,
    body: TemplateDuplicate,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/environment-templates/{template_id}/duplicate".format(
            template_id=quote(str(template_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Template:
    if response.status_code == 201:
        response_201 = Template.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
