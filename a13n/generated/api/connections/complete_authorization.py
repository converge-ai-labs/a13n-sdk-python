from typing import Any

import httpx

from ...models.callback_outcome import CallbackOutcome
from ...types import OMIT, Omit


def build_request(
    *,
    state: str,
    code: str | Omit | None = OMIT,
    error: str | Omit | None = OMIT,
    iss: str | Omit | None = OMIT,
    session_uri: str | Omit | None = OMIT,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["state"] = state

    json_code: str | Omit | None
    if isinstance(code, Omit):
        json_code = OMIT
    else:
        json_code = code
    params["code"] = json_code

    json_error: str | Omit | None
    if isinstance(error, Omit):
        json_error = OMIT
    else:
        json_error = error
    params["error"] = json_error

    json_iss: str | Omit | None
    if isinstance(iss, Omit):
        json_iss = OMIT
    else:
        json_iss = iss
    params["iss"] = json_iss

    json_session_uri: str | Omit | None
    if isinstance(session_uri, Omit):
        json_session_uri = OMIT
    else:
        json_session_uri = session_uri
    params["session_uri"] = json_session_uri

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/connections/callback",
        "params": params,
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Any | CallbackOutcome:
    if response.status_code == 200:
        response_200 = CallbackOutcome.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
