from typing import Any
from urllib.parse import quote

import httpx

from ...models.item_kind import ItemKind
from ...models.item_page import ItemPage
from ...models.item_state import ItemState
from ...models.read_view import ReadView
from ...models.run_items import RunItems
from ...types import OMIT, Omit


def build_request(
    run_id: str,
    *,
    before: int | Omit | None = OMIT,
    after: int | Omit | None = OMIT,
    limit: int | Omit | None = OMIT,
    view: ReadView | Omit = OMIT,
    kind: ItemKind | Omit | None = OMIT,
    state: ItemState | Omit | None = OMIT,
    tool_name: str | Omit | None = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_before: int | Omit | None
    if isinstance(before, Omit):
        json_before = OMIT
    else:
        json_before = before
    params["before"] = json_before

    json_after: int | Omit | None
    if isinstance(after, Omit):
        json_after = OMIT
    else:
        json_after = after
    params["after"] = json_after

    json_limit: int | Omit | None
    if isinstance(limit, Omit):
        json_limit = OMIT
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_view: str | Omit = OMIT
    if not isinstance(view, Omit):
        json_view = str(view)

    params["view"] = json_view

    json_kind: str | Omit | None
    if isinstance(kind, Omit):
        json_kind = OMIT
    elif isinstance(kind, ItemKind):
        json_kind = str(kind)
    else:
        json_kind = kind
    params["kind"] = json_kind

    json_state: str | Omit | None
    if isinstance(state, Omit):
        json_state = OMIT
    elif isinstance(state, ItemState):
        json_state = str(state)
    else:
        json_state = state
    params["state"] = json_state

    json_tool_name: str | Omit | None
    if isinstance(tool_name, Omit):
        json_tool_name = OMIT
    else:
        json_tool_name = tool_name
    params["tool_name"] = json_tool_name

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/runs/{run_id}/items".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> ItemPage | RunItems:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> ItemPage | RunItems:
            from a13n._union import choose_union

            branch = choose_union(data, "3f7fc66125a1")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_0 = RunItems.from_dict(data)

                return response_200_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                response_200_type_1 = ItemPage.from_dict(data)

                return response_200_type_1
            raise ValueError("Value does not match its Service union branch")

        response_200 = _parse_response_200(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
