from typing import Any
from urllib.parse import quote

import httpx

from ...models.credential import Credential
from ...models.credential_rotation import CredentialRotation
from ...types import OMIT, Omit


def build_request(
    credential_id: str,
    *,
    body: CredentialRotation,
    if_match: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if if_match is not None and not isinstance(if_match, Omit):
        headers["If-Match"] = if_match

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/egress-credentials/{credential_id}/value".format(
            credential_id=quote(str(credential_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Credential:
    if response.status_code == 202:
        response_202 = Credential.from_dict(response.json())

        return response_202

    raise ValueError("No parser for accepted status")
