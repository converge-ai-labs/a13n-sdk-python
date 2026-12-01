from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.pricing_constraint_kind import PricingConstraintKind
from ..types import OMIT, Omit

T = TypeVar("T", bound="PricingConstraint")


@_attrs_define(repr=False)
class PricingConstraint:
    """A stable condition selecting one ordered model price rule.

    Attributes:
        end_time (None | str | Omit):
        kind (PricingConstraintKind | Omit):
        start_date (datetime.date | None | Omit):
        start_time (None | str | Omit):
        weekdays (list[int] | Omit):
    """

    end_time: str | Omit | None = OMIT
    kind: PricingConstraintKind | Omit = OMIT
    start_date: datetime.date | Omit | None = OMIT
    start_time: str | Omit | None = OMIT
    weekdays: list[int] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        end_time: str | Omit | None
        if isinstance(self.end_time, Omit):
            end_time = OMIT
        else:
            end_time = self.end_time

        kind: str | Omit = OMIT
        if not isinstance(self.kind, Omit):
            kind = self.kind.value

        start_date: str | Omit | None
        if isinstance(self.start_date, Omit):
            start_date = OMIT
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        start_time: str | Omit | None
        if isinstance(self.start_time, Omit):
            start_time = OMIT
        else:
            start_time = self.start_time

        weekdays: list[int] | Omit = OMIT
        if not isinstance(self.weekdays, Omit):
            weekdays = self.weekdays

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if end_time is not OMIT:
            field_dict["end_time"] = end_time
        if kind is not OMIT:
            field_dict["kind"] = kind
        if start_date is not OMIT:
            field_dict["start_date"] = start_date
        if start_time is not OMIT:
            field_dict["start_time"] = start_time
        if weekdays is not OMIT:
            field_dict["weekdays"] = weekdays

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_end_time(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        end_time = _parse_end_time(d.pop("end_time", OMIT))

        _kind = d.pop("kind", OMIT)
        kind: PricingConstraintKind | Omit
        if isinstance(_kind, Omit):
            kind = OMIT
        else:
            kind = PricingConstraintKind(_kind)

        def _parse_start_date(data: object) -> datetime.date | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | Omit | None, data)

        start_date = _parse_start_date(d.pop("start_date", OMIT))

        def _parse_start_time(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        start_time = _parse_start_time(d.pop("start_time", OMIT))

        weekdays = cast(list[int], d.pop("weekdays", OMIT))

        pricing_constraint = cls(
            end_time=end_time,
            kind=kind,
            start_date=start_date,
            start_time=start_time,
            weekdays=weekdays,
        )

        return pricing_constraint
