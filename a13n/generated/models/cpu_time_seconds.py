from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="CpuTimeSeconds")


@_attrs_define(repr=False)
class CpuTimeSeconds:
    """
    Attributes:
        idle (float | None | Omit):
        iowait (float | None | Omit):
        irq (float | None | Omit):
        nice (float | None | Omit):
        softirq (float | None | Omit):
        steal (float | None | Omit):
        system (float | None | Omit):
        user (float | None | Omit):
    """

    idle: float | Omit | None = OMIT
    iowait: float | Omit | None = OMIT
    irq: float | Omit | None = OMIT
    nice: float | Omit | None = OMIT
    softirq: float | Omit | None = OMIT
    steal: float | Omit | None = OMIT
    system: float | Omit | None = OMIT
    user: float | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        idle: float | Omit | None
        if isinstance(self.idle, Omit):
            idle = OMIT
        else:
            idle = self.idle

        iowait: float | Omit | None
        if isinstance(self.iowait, Omit):
            iowait = OMIT
        else:
            iowait = self.iowait

        irq: float | Omit | None
        if isinstance(self.irq, Omit):
            irq = OMIT
        else:
            irq = self.irq

        nice: float | Omit | None
        if isinstance(self.nice, Omit):
            nice = OMIT
        else:
            nice = self.nice

        softirq: float | Omit | None
        if isinstance(self.softirq, Omit):
            softirq = OMIT
        else:
            softirq = self.softirq

        steal: float | Omit | None
        if isinstance(self.steal, Omit):
            steal = OMIT
        else:
            steal = self.steal

        system: float | Omit | None
        if isinstance(self.system, Omit):
            system = OMIT
        else:
            system = self.system

        user: float | Omit | None
        if isinstance(self.user, Omit):
            user = OMIT
        else:
            user = self.user

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if idle is not OMIT:
            field_dict["idle"] = idle
        if iowait is not OMIT:
            field_dict["iowait"] = iowait
        if irq is not OMIT:
            field_dict["irq"] = irq
        if nice is not OMIT:
            field_dict["nice"] = nice
        if softirq is not OMIT:
            field_dict["softirq"] = softirq
        if steal is not OMIT:
            field_dict["steal"] = steal
        if system is not OMIT:
            field_dict["system"] = system
        if user is not OMIT:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_idle(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        idle = _parse_idle(d.pop("idle", OMIT))

        def _parse_iowait(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        iowait = _parse_iowait(d.pop("iowait", OMIT))

        def _parse_irq(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        irq = _parse_irq(d.pop("irq", OMIT))

        def _parse_nice(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        nice = _parse_nice(d.pop("nice", OMIT))

        def _parse_softirq(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        softirq = _parse_softirq(d.pop("softirq", OMIT))

        def _parse_steal(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        steal = _parse_steal(d.pop("steal", OMIT))

        def _parse_system(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        system = _parse_system(d.pop("system", OMIT))

        def _parse_user(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        user = _parse_user(d.pop("user", OMIT))

        cpu_time_seconds = cls(
            idle=idle,
            iowait=iowait,
            irq=irq,
            nice=nice,
            softirq=softirq,
            steal=steal,
            system=system,
            user=user,
        )

        return cpu_time_seconds
