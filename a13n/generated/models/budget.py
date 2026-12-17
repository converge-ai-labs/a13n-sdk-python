from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.budget_metric import BudgetMetric
from ..models.budget_mode import BudgetMode
from ..models.budget_period import BudgetPeriod
from ..models.budget_scope import BudgetScope
from ..models.budget_state import BudgetState

T = TypeVar("T", bound="Budget")


@_attrs_define(repr=False)
class Budget:
    """
    Attributes:
        agent_id (None | str):
        as_of (datetime.datetime):
        blocking (bool):
        created_at (datetime.datetime):
        created_by_id (str):
        effective_start (datetime.datetime):
        enabled (bool):
        id (str):
        last_reset_at (datetime.datetime | None):
        limit_amount (str):
        metric (BudgetMetric):
        mode (BudgetMode):
        organization_id (str):
        period (BudgetPeriod):
        period_end (datetime.datetime):
        period_start (datetime.datetime):
        principal_id (None | str):
        progress_percent (float):
        requests (int):
        reset_day (int | None):
        reset_hour (int):
        scope (BudgetScope):
        spent_amount (str):
        state (BudgetState):
        target_active (bool):
        target_name (str):
        timezone (str):
        unpriced_requests (int):
        updated_at (datetime.datetime):
        updated_by_id (str):
        version (int):
        warning_percent (int | None):
        workspace_id (str):
    """

    agent_id: str | None
    as_of: datetime.datetime
    blocking: bool
    created_at: datetime.datetime
    created_by_id: str
    effective_start: datetime.datetime
    enabled: bool
    id: str
    last_reset_at: datetime.datetime | None
    limit_amount: str
    metric: BudgetMetric
    mode: BudgetMode
    organization_id: str
    period: BudgetPeriod
    period_end: datetime.datetime
    period_start: datetime.datetime
    principal_id: str | None
    progress_percent: float
    requests: int
    reset_day: int | None
    reset_hour: int
    scope: BudgetScope
    spent_amount: str
    state: BudgetState
    target_active: bool
    target_name: str
    timezone: str
    unpriced_requests: int
    updated_at: datetime.datetime
    updated_by_id: str
    version: int
    warning_percent: int | None
    workspace_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id: str | None
        agent_id = self.agent_id

        as_of = self.as_of.isoformat()

        blocking = self.blocking

        created_at = self.created_at.isoformat()

        created_by_id = self.created_by_id

        effective_start = self.effective_start.isoformat()

        enabled = self.enabled

        id = self.id

        last_reset_at: str | None
        if isinstance(self.last_reset_at, datetime.datetime):
            last_reset_at = self.last_reset_at.isoformat()
        else:
            last_reset_at = self.last_reset_at

        limit_amount = self.limit_amount

        metric = self.metric.value

        mode = self.mode.value

        organization_id = self.organization_id

        period = self.period.value

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        principal_id: str | None
        principal_id = self.principal_id

        progress_percent = self.progress_percent

        requests = self.requests

        reset_day: int | None
        reset_day = self.reset_day

        reset_hour = self.reset_hour

        scope = self.scope.value

        spent_amount = self.spent_amount

        state = self.state.value

        target_active = self.target_active

        target_name = self.target_name

        timezone = self.timezone

        unpriced_requests = self.unpriced_requests

        updated_at = self.updated_at.isoformat()

        updated_by_id = self.updated_by_id

        version = self.version

        warning_percent: int | None
        warning_percent = self.warning_percent

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "as_of": as_of,
                "blocking": blocking,
                "created_at": created_at,
                "created_by_id": created_by_id,
                "effective_start": effective_start,
                "enabled": enabled,
                "id": id,
                "last_reset_at": last_reset_at,
                "limit_amount": limit_amount,
                "metric": metric,
                "mode": mode,
                "organization_id": organization_id,
                "period": period,
                "period_end": period_end,
                "period_start": period_start,
                "principal_id": principal_id,
                "progress_percent": progress_percent,
                "requests": requests,
                "reset_day": reset_day,
                "reset_hour": reset_hour,
                "scope": scope,
                "spent_amount": spent_amount,
                "state": state,
                "target_active": target_active,
                "target_name": target_name,
                "timezone": timezone,
                "unpriced_requests": unpriced_requests,
                "updated_at": updated_at,
                "updated_by_id": updated_by_id,
                "version": version,
                "warning_percent": warning_percent,
                "workspace_id": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agent_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        blocking = d.pop("blocking")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_id = d.pop("created_by_id")

        effective_start = datetime.datetime.fromisoformat(d.pop("effective_start"))

        enabled = d.pop("enabled")

        id = d.pop("id")

        def _parse_last_reset_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            last_reset_at_type_0 = datetime.datetime.fromisoformat(data)

            return last_reset_at_type_0

        last_reset_at = _parse_last_reset_at(d.pop("last_reset_at"))

        limit_amount = d.pop("limit_amount")

        metric = BudgetMetric(d.pop("metric"))

        mode = BudgetMode(d.pop("mode"))

        organization_id = d.pop("organization_id")

        period = BudgetPeriod(d.pop("period"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        def _parse_principal_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        principal_id = _parse_principal_id(d.pop("principal_id"))

        progress_percent = d.pop("progress_percent")

        requests = d.pop("requests")

        def _parse_reset_day(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        reset_day = _parse_reset_day(d.pop("reset_day"))

        reset_hour = d.pop("reset_hour")

        scope = BudgetScope(d.pop("scope"))

        spent_amount = d.pop("spent_amount")

        state = BudgetState(d.pop("state"))

        target_active = d.pop("target_active")

        target_name = d.pop("target_name")

        timezone = d.pop("timezone")

        unpriced_requests = d.pop("unpriced_requests")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        updated_by_id = d.pop("updated_by_id")

        version = d.pop("version")

        def _parse_warning_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        warning_percent = _parse_warning_percent(d.pop("warning_percent"))

        workspace_id = d.pop("workspace_id")

        budget = cls(
            agent_id=agent_id,
            as_of=as_of,
            blocking=blocking,
            created_at=created_at,
            created_by_id=created_by_id,
            effective_start=effective_start,
            enabled=enabled,
            id=id,
            last_reset_at=last_reset_at,
            limit_amount=limit_amount,
            metric=metric,
            mode=mode,
            organization_id=organization_id,
            period=period,
            period_end=period_end,
            period_start=period_start,
            principal_id=principal_id,
            progress_percent=progress_percent,
            requests=requests,
            reset_day=reset_day,
            reset_hour=reset_hour,
            scope=scope,
            spent_amount=spent_amount,
            state=state,
            target_active=target_active,
            target_name=target_name,
            timezone=timezone,
            unpriced_requests=unpriced_requests,
            updated_at=updated_at,
            updated_by_id=updated_by_id,
            version=version,
            warning_percent=warning_percent,
            workspace_id=workspace_id,
        )

        budget.additional_properties = d
        return budget

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
