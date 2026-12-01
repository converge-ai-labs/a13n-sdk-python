from typing import Any

import httpx


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/readyz",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    raise ValueError("No parser for accepted status")
