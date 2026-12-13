from typing import Any
from urllib.parse import quote

import httpx

from ...models.browse import Browse
from ...models.directory import Directory
from ...models.document import Document
from ...models.file_location import FileLocation
from ...models.locate import Locate
from ...models.read import Read
from ...models.write import Write
from ...types import OMIT, Omit


def build_request(
    thread_id: str,
    mount_name: str,
    *,
    body: Browse | Locate | Read | Write,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/threads/{thread_id}/environments/{mount_name}/files".format(
            thread_id=quote(str(thread_id), safe=""),
            mount_name=quote(str(mount_name), safe=""),
        ),
    }

    if isinstance(body, Browse):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, Locate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, Read):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> Directory | Document | FileLocation:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> Directory | Document | FileLocation:
            from a13n._union import choose_union

            branch = choose_union(data, "7972cee96233")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = Directory.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = Document.from_dict(data)

                return response_200_type_1
            if branch == 2:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_2 = FileLocation.from_dict(data)

                return response_200_type_2
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
