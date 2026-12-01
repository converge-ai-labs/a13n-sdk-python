from typing import Any, cast
from urllib.parse import quote

import httpx

from ...models.creation_progress import CreationProgress
from ...types import OMIT, Omit


def build_request(
    environment_id: str,
    *,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/environments/{environment_id}/creation".format(
            environment_id=quote(str(environment_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> CreationProgress | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> CreationProgress | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = CreationProgress.from_dict(data)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreationProgress | None, data)

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
