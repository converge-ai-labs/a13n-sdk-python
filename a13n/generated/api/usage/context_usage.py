from typing import Any, cast

import httpx

from ...models.context_usage import ContextUsage
from ...types import OMIT, Omit


def build_request(
    *,
    thread_id: str | Omit | None = OMIT,
    run_id: str | Omit | None = OMIT,
    record_id: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_thread_id: str | Omit | None
    if isinstance(thread_id, Omit):
        json_thread_id = OMIT
    else:
        json_thread_id = thread_id
    params["thread_id"] = json_thread_id

    json_run_id: str | Omit | None
    if isinstance(run_id, Omit):
        json_run_id = OMIT
    else:
        json_run_id = run_id
    params["run_id"] = json_run_id

    json_record_id: str | Omit | None
    if isinstance(record_id, Omit):
        json_record_id = OMIT
    else:
        json_record_id = record_id
    params["record_id"] = json_record_id

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/usage/context",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ContextUsage | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ContextUsage | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = ContextUsage.from_dict(data)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContextUsage | None, data)

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
