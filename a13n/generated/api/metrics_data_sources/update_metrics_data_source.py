from typing import Any
from urllib.parse import quote

import httpx

from ...models.data_source import DataSource
from ...models.data_source_update import DataSourceUpdate
from ...types import OMIT, Omit


def build_request(
    source_id: str,
    *,
    body: DataSourceUpdate,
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
        "url": "/api/v1/metrics-data-sources/{source_id}".format(
            source_id=quote(str(source_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> DataSource:
    if response.status_code == 200:
        response_200 = DataSource.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
