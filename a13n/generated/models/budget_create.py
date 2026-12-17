from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.budget_metric import BudgetMetric
from ..models.budget_mode import BudgetMode
from ..models.budget_period import BudgetPeriod
from ..models.budget_scope import BudgetScope
from ..types import OMIT, Omit

T = TypeVar("T", bound="BudgetCreate")


@_attrs_define(repr=False)
class BudgetCreate:
    """
    Attributes:
        limit_amount (float | str):
        metric (BudgetMetric):
        mode (BudgetMode):
        period (BudgetPeriod):
        scope (BudgetScope):
        agent_id (None | str | Omit):
        enabled (bool | Omit):
        principal_id (None | str | Omit):
        reset_day (int | None | Omit):
        reset_hour (int | Omit):
        timezone (str | Omit):
        warning_percent (int | None | Omit):
    """

    limit_amount: float | str
    metric: BudgetMetric
    mode: BudgetMode
    period: BudgetPeriod
    scope: BudgetScope
    agent_id: str | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    principal_id: str | Omit | None = OMIT
    reset_day: int | Omit | None = OMIT
    reset_hour: int | Omit = OMIT
    timezone: str | Omit = OMIT
    warning_percent: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        if self.enabled is None:
            raise ValueError("enabled cannot be null")
        if self.limit_amount is None:
            raise ValueError("limit_amount cannot be null")
        if self.metric is None:
            raise ValueError("metric cannot be null")
        if self.mode is None:
            raise ValueError("mode cannot be null")
        if self.period is None:
            raise ValueError("period cannot be null")
        if self.reset_hour is None:
            raise ValueError("reset_hour cannot be null")
        if self.scope is None:
            raise ValueError("scope cannot be null")
        if self.timezone is None:
            raise ValueError("timezone cannot be null")
        if isinstance(self.limit_amount, bool):
            raise ValueError("limit_amount cannot be a boolean")
        limit_amount: float | str
        limit_amount = self.limit_amount

        metric = self.metric.value

        mode = self.mode.value

        period = self.period.value

        scope = self.scope.value

        agent_id: str | Omit | None
        if isinstance(self.agent_id, Omit):
            agent_id = OMIT
        else:
            agent_id = self.agent_id

        enabled = self.enabled

        principal_id: str | Omit | None
        if isinstance(self.principal_id, Omit):
            principal_id = OMIT
        else:
            principal_id = self.principal_id

        reset_day: int | Omit | None
        if isinstance(self.reset_day, Omit):
            reset_day = OMIT
        else:
            reset_day = self.reset_day

        reset_hour = self.reset_hour

        timezone = self.timezone

        warning_percent: int | Omit | None
        if isinstance(self.warning_percent, Omit):
            warning_percent = OMIT
        else:
            warning_percent = self.warning_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "limit_amount": limit_amount,
                "metric": metric,
                "mode": mode,
                "period": period,
                "scope": scope,
            }
        )
        if agent_id is not OMIT:
            field_dict["agent_id"] = agent_id
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if principal_id is not OMIT:
            field_dict["principal_id"] = principal_id
        if reset_day is not OMIT:
            field_dict["reset_day"] = reset_day
        if reset_hour is not OMIT:
            field_dict["reset_hour"] = reset_hour
        if timezone is not OMIT:
            field_dict["timezone"] = timezone
        if warning_percent is not OMIT:
            field_dict["warning_percent"] = warning_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_limit_amount(data: object) -> float | str:
            from a13n._union import choose_union

            branch = choose_union(data, "505610e260fa")
            if branch == 0:
                return cast(float, data)
            if branch == 1:
                return cast(str, data)
            raise ValueError("Value does not match its Service union branch")

        limit_amount = _parse_limit_amount(d.pop("limit_amount"))

        metric = BudgetMetric(d.pop("metric"))

        mode = BudgetMode(d.pop("mode"))

        period = BudgetPeriod(d.pop("period"))

        scope = BudgetScope(d.pop("scope"))

        def _parse_agent_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id", OMIT))

        enabled = d.pop("enabled", OMIT)

        def _parse_principal_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        principal_id = _parse_principal_id(d.pop("principal_id", OMIT))

        def _parse_reset_day(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        reset_day = _parse_reset_day(d.pop("reset_day", OMIT))

        reset_hour = d.pop("reset_hour", OMIT)

        timezone = d.pop("timezone", OMIT)

        def _parse_warning_percent(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        warning_percent = _parse_warning_percent(d.pop("warning_percent", OMIT))

        budget_create = cls(
            limit_amount=limit_amount,
            metric=metric,
            mode=mode,
            period=period,
            scope=scope,
            agent_id=agent_id,
            enabled=enabled,
            principal_id=principal_id,
            reset_day=reset_day,
            reset_hour=reset_hour,
            timezone=timezone,
            warning_percent=warning_percent,
        )

        return budget_create
