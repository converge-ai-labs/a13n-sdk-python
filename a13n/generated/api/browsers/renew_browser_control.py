from typing import Any
from urllib.parse import quote

import httpx

from ...models.browser import Browser
from ...models.renew_control import RenewControl
from ...types import OMIT, Omit


def build_request(
    browser_id: str,
    *,
    body: RenewControl,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/browsers/{browser_id}/renew".format(
            browser_id=quote(str(browser_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Browser:
    if response.status_code == 200:
        response_200 = Browser.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
