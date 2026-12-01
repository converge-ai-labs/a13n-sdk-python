from typing import Any
from urllib.parse import quote

import httpx

from ...models.message import Message
from ...models.submission_receipt import SubmissionReceipt
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    *,
    body: Message,
    idempotency_key: str,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/threads/{thread_id}/inbox".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> SubmissionReceipt:
    if response.status_code == 200:
        response_200 = SubmissionReceipt.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SubmissionReceipt.from_dict(response.json())

        return response_201

    raise ValueError("No parser for accepted status")
