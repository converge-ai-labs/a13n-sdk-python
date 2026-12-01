from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx

from ...types import OMIT, File, Omit


def build_request(
    name: str,
    *,
    package_digest: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_package_digest: str | Omit | None
    if isinstance(package_digest, Omit):
        json_package_digest = OMIT
    else:
        json_package_digest = package_digest
    params["package_digest"] = json_package_digest

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/builtin-skills/{name}/content".format(
            name=quote(str(name), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    raise ValueError("No parser for accepted status")
