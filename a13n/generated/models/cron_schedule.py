from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="CronSchedule")


@_attrs_define(repr=False)
class CronSchedule:
    """
    Attributes:
        expression (str):
        timezone (str):
        type_ (Literal['cron'] | Omit):
    """

    expression: str
    timezone: str
    type_: Literal["cron"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        expression = self.expression

        timezone = self.timezone

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
                "timezone": timezone,
            }
        )
        if type_ is not OMIT:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expression = d.pop("expression")

        timezone = d.pop("timezone")

        type_ = d.pop("type", OMIT)
        if not isinstance(type_, Omit) and (type_ != "cron" or type(type_) is not str):
            raise ValueError("type does not match its Service const")
        type_ = cast(Literal["cron"] | Omit, type_)

        cron_schedule = cls(
            expression=expression,
            timezone=timezone,
            type_=type_,
        )

        return cron_schedule
