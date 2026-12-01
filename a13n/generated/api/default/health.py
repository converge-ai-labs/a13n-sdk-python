from typing import Any

import httpx

from ...models.health_response_health import HealthResponseHealth


def build_request() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/healthz",
    }

    return _kwargs


def _parse_response(response: httpx.Response) -> HealthResponseHealth | None:
    if response.status_code == 200:
        response_200 = HealthResponseHealth.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
