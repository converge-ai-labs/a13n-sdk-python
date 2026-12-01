from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="MemoryEvents")


@_attrs_define(repr=False)
class MemoryEvents:
    """
    Attributes:
        high (int | None | Omit):
        low (int | None | Omit):
        max_ (int | None | Omit):
        oom (int | None | Omit):
        oom_group_kill (int | None | Omit):
        oom_kill (int | None | Omit):
    """

    high: int | Omit | None = OMIT
    low: int | Omit | None = OMIT
    max_: int | Omit | None = OMIT
    oom: int | Omit | None = OMIT
    oom_group_kill: int | Omit | None = OMIT
    oom_kill: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        high: int | Omit | None
        if isinstance(self.high, Omit):
            high = OMIT
        else:
            high = self.high

        low: int | Omit | None
        if isinstance(self.low, Omit):
            low = OMIT
        else:
            low = self.low

        max_: int | Omit | None
        if isinstance(self.max_, Omit):
            max_ = OMIT
        else:
            max_ = self.max_

        oom: int | Omit | None
        if isinstance(self.oom, Omit):
            oom = OMIT
        else:
            oom = self.oom

        oom_group_kill: int | Omit | None
        if isinstance(self.oom_group_kill, Omit):
            oom_group_kill = OMIT
        else:
            oom_group_kill = self.oom_group_kill

        oom_kill: int | Omit | None
        if isinstance(self.oom_kill, Omit):
            oom_kill = OMIT
        else:
            oom_kill = self.oom_kill

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if high is not OMIT:
            field_dict["high"] = high
        if low is not OMIT:
            field_dict["low"] = low
        if max_ is not OMIT:
            field_dict["max"] = max_
        if oom is not OMIT:
            field_dict["oom"] = oom
        if oom_group_kill is not OMIT:
            field_dict["oom_group_kill"] = oom_group_kill
        if oom_kill is not OMIT:
            field_dict["oom_kill"] = oom_kill

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_high(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        high = _parse_high(d.pop("high", OMIT))

        def _parse_low(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        low = _parse_low(d.pop("low", OMIT))

        def _parse_max_(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        max_ = _parse_max_(d.pop("max", OMIT))

        def _parse_oom(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        oom = _parse_oom(d.pop("oom", OMIT))

        def _parse_oom_group_kill(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        oom_group_kill = _parse_oom_group_kill(d.pop("oom_group_kill", OMIT))

        def _parse_oom_kill(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        oom_kill = _parse_oom_kill(d.pop("oom_kill", OMIT))

        memory_events = cls(
            high=high,
            low=low,
            max_=max_,
            oom=oom,
            oom_group_kill=oom_group_kill,
            oom_kill=oom_kill,
        )

        return memory_events
