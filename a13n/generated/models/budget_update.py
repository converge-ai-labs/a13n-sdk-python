from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.budget_mode import BudgetMode
from ..models.budget_period import BudgetPeriod
from ..types import OMIT, Omit

T = TypeVar("T", bound="BudgetUpdate")


@_attrs_define(repr=False)
class BudgetUpdate:
    """
    Attributes:
        enabled (bool | Omit):
        limit_amount (float | str | Omit):
        mode (BudgetMode | Omit):
        period (BudgetPeriod | Omit):
        reset_day (int | None | Omit):
        reset_hour (int | Omit):
        timezone (str | Omit):
        warning_percent (int | None | Omit):
    """

    enabled: bool | Omit = OMIT
    limit_amount: float | str | Omit = OMIT
    mode: BudgetMode | Omit = OMIT
    period: BudgetPeriod | Omit = OMIT
    reset_day: int | Omit | None = OMIT
    reset_hour: int | Omit = OMIT
    timezone: str | Omit = OMIT
    warning_percent: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        if self.enabled is None:
            raise ValueError("enabled cannot be null")
        if self.limit_amount is None:
            raise ValueError("limit_amount cannot be null")
        if self.mode is None:
            raise ValueError("mode cannot be null")
        if self.period is None:
            raise ValueError("period cannot be null")
        if self.reset_hour is None:
            raise ValueError("reset_hour cannot be null")
        if self.timezone is None:
            raise ValueError("timezone cannot be null")
        if isinstance(self.limit_amount, bool):
            raise ValueError("limit_amount cannot be a boolean")
        enabled = self.enabled

        limit_amount: float | str | Omit
        if isinstance(self.limit_amount, Omit):
            limit_amount = OMIT
        else:
            limit_amount = self.limit_amount

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        period: str | Omit = OMIT
        if not isinstance(self.period, Omit):
            period = self.period.value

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

        field_dict.update({})
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if limit_amount is not OMIT:
            field_dict["limit_amount"] = limit_amount
        if mode is not OMIT:
            field_dict["mode"] = mode
        if period is not OMIT:
            field_dict["period"] = period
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
        for field in ("enabled", "limit_amount", "mode", "period", "reset_hour", "timezone"):
            if src_dict.get(field, OMIT) is None:
                raise ValueError(f"{field} cannot be null")
        d = dict(src_dict)
        enabled = d.pop("enabled", OMIT)

        def _parse_limit_amount(data: object) -> float | str | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "505610e260fa")
            if branch == 0:
                return cast(float, data)
            if branch == 1:
                return cast(str, data)
            raise ValueError("Value does not match its Service union branch")

        limit_amount = _parse_limit_amount(d.pop("limit_amount", OMIT))

        _mode = d.pop("mode", OMIT)
        mode: BudgetMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = BudgetMode(_mode)

        _period = d.pop("period", OMIT)
        period: BudgetPeriod | Omit
        if isinstance(_period, Omit):
            period = OMIT
        else:
            period = BudgetPeriod(_period)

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

        budget_update = cls(
            enabled=enabled,
            limit_amount=limit_amount,
            mode=mode,
            period=period,
            reset_day=reset_day,
            reset_hour=reset_hour,
            timezone=timezone,
            warning_percent=warning_percent,
        )

        return budget_update
