import datetime
from typing import Any

import httpx

from ...models.usage_overview import UsageOverview
from ...models.usage_overview_group_by_type_0 import UsageOverviewGroupByType0
from ...models.usage_overview_metric import UsageOverviewMetric
from ...types import OMIT, Omit


def build_request(
    *,
    start: datetime.datetime,
    end: datetime.datetime,
    principal_id: str | Omit | None = OMIT,
    group_by: Omit | UsageOverviewGroupByType0 | None = OMIT,
    metric: UsageOverviewMetric | Omit = OMIT,
    timezone: str | Omit = OMIT,
    x_workspace_id: str | Omit | None = OMIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if x_workspace_id is not None and not isinstance(x_workspace_id, Omit):
        headers["X-Workspace-ID"] = x_workspace_id

    params: dict[str, Any] = {}

    json_start = start.isoformat()
    params["start"] = json_start

    json_end = end.isoformat()
    params["end"] = json_end

    json_principal_id: str | Omit | None
    if isinstance(principal_id, Omit):
        json_principal_id = OMIT
    else:
        json_principal_id = principal_id
    params["principal_id"] = json_principal_id

    json_group_by: str | Omit | None
    if isinstance(group_by, Omit):
        json_group_by = OMIT
    elif isinstance(group_by, UsageOverviewGroupByType0):
        json_group_by = str(group_by)
    else:
        json_group_by = group_by
    params["group_by"] = json_group_by

    json_metric: str | Omit = OMIT
    if not isinstance(metric, Omit):
        json_metric = str(metric)

    params["metric"] = json_metric

    params["timezone"] = timezone

    params = {k: v for k, v in params.items() if v is not OMIT and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/usage/overview",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(response: httpx.Response) -> UsageOverview:
    if response.status_code == 200:
        response_200 = UsageOverview.from_dict(response.json())

        return response_200

    raise ValueError("No parser for accepted status")
