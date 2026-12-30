from typing import Any
from urllib.parse import quote

import httpx

from ...models.secret_store import SecretStore
from ...models.secret_store_update import SecretStoreUpdate
from ...types import OMIT, Omit


def build_request(
    store_id: str,
    *,
    body: SecretStoreUpdate,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/secret-stores/{store_id}".format(
            store_id=quote(str(store_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SecretStore:
    if response.status_code == 200:
        response_200 = SecretStore.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
