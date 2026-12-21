from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.disk_metrics import DiskMetrics
    from ..models.limited_cpu_limit import LimitedCpuLimit
    from ..models.limited_memory_limit import LimitedMemoryLimit
    from ..models.memory_events import MemoryEvents
    from ..models.pressures import Pressures
    from ..models.unlimited_cpu_limit import UnlimitedCpuLimit
    from ..models.unlimited_memory_limit import UnlimitedMemoryLimit


T = TypeVar("T", bound="CgroupMetrics")


@_attrs_define(repr=False)
class CgroupMetrics:
    """
    Attributes:
        memory_events (MemoryEvents):
        pressure (Pressures):
        cpu_max (LimitedCpuLimit | None | UnlimitedCpuLimit | Omit):
        cpu_periods_total (int | None | Omit):
        cpu_system_usec (int | None | Omit):
        cpu_throttled_periods_total (int | None | Omit):
        cpu_throttled_usec (int | None | Omit):
        cpu_usage_usec (int | None | Omit):
        cpu_user_usec (int | None | Omit):
        io (DiskMetrics | None | Omit):
        memory_current_bytes (int | None | Omit):
        memory_max (LimitedMemoryLimit | None | UnlimitedMemoryLimit | Omit):
        pids_current (int | None | Omit):
        pids_limit (int | None | Omit):
        pids_unlimited (bool | None | Omit):
    """

    memory_events: MemoryEvents
    pressure: Pressures
    cpu_max: LimitedCpuLimit | UnlimitedCpuLimit | Omit | None = OMIT
    cpu_periods_total: int | Omit | None = OMIT
    cpu_system_usec: int | Omit | None = OMIT
    cpu_throttled_periods_total: int | Omit | None = OMIT
    cpu_throttled_usec: int | Omit | None = OMIT
    cpu_usage_usec: int | Omit | None = OMIT
    cpu_user_usec: int | Omit | None = OMIT
    io: DiskMetrics | Omit | None = OMIT
    memory_current_bytes: int | Omit | None = OMIT
    memory_max: LimitedMemoryLimit | UnlimitedMemoryLimit | Omit | None = OMIT
    pids_current: int | Omit | None = OMIT
    pids_limit: int | Omit | None = OMIT
    pids_unlimited: bool | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.disk_metrics import DiskMetrics
        from ..models.limited_cpu_limit import LimitedCpuLimit
        from ..models.limited_memory_limit import LimitedMemoryLimit
        from ..models.unlimited_cpu_limit import UnlimitedCpuLimit
        from ..models.unlimited_memory_limit import UnlimitedMemoryLimit

        memory_events = self.memory_events.to_dict()

        pressure = self.pressure.to_dict()

        cpu_max: dict[str, Any] | Omit | None
        if isinstance(self.cpu_max, Omit):
            cpu_max = OMIT
        elif isinstance(self.cpu_max, UnlimitedCpuLimit):
            cpu_max = self.cpu_max.to_dict()
        elif isinstance(self.cpu_max, LimitedCpuLimit):
            cpu_max = self.cpu_max.to_dict()
        else:
            cpu_max = self.cpu_max

        cpu_periods_total: int | Omit | None
        if isinstance(self.cpu_periods_total, Omit):
            cpu_periods_total = OMIT
        else:
            cpu_periods_total = self.cpu_periods_total

        cpu_system_usec: int | Omit | None
        if isinstance(self.cpu_system_usec, Omit):
            cpu_system_usec = OMIT
        else:
            cpu_system_usec = self.cpu_system_usec

        cpu_throttled_periods_total: int | Omit | None
        if isinstance(self.cpu_throttled_periods_total, Omit):
            cpu_throttled_periods_total = OMIT
        else:
            cpu_throttled_periods_total = self.cpu_throttled_periods_total

        cpu_throttled_usec: int | Omit | None
        if isinstance(self.cpu_throttled_usec, Omit):
            cpu_throttled_usec = OMIT
        else:
            cpu_throttled_usec = self.cpu_throttled_usec

        cpu_usage_usec: int | Omit | None
        if isinstance(self.cpu_usage_usec, Omit):
            cpu_usage_usec = OMIT
        else:
            cpu_usage_usec = self.cpu_usage_usec

        cpu_user_usec: int | Omit | None
        if isinstance(self.cpu_user_usec, Omit):
            cpu_user_usec = OMIT
        else:
            cpu_user_usec = self.cpu_user_usec

        io: dict[str, Any] | Omit | None
        if isinstance(self.io, Omit):
            io = OMIT
        elif isinstance(self.io, DiskMetrics):
            io = self.io.to_dict()
        else:
            io = self.io

        memory_current_bytes: int | Omit | None
        if isinstance(self.memory_current_bytes, Omit):
            memory_current_bytes = OMIT
        else:
            memory_current_bytes = self.memory_current_bytes

        memory_max: dict[str, Any] | Omit | None
        if isinstance(self.memory_max, Omit):
            memory_max = OMIT
        elif isinstance(self.memory_max, UnlimitedMemoryLimit):
            memory_max = self.memory_max.to_dict()
        elif isinstance(self.memory_max, LimitedMemoryLimit):
            memory_max = self.memory_max.to_dict()
        else:
            memory_max = self.memory_max

        pids_current: int | Omit | None
        if isinstance(self.pids_current, Omit):
            pids_current = OMIT
        else:
            pids_current = self.pids_current

        pids_limit: int | Omit | None
        if isinstance(self.pids_limit, Omit):
            pids_limit = OMIT
        else:
            pids_limit = self.pids_limit

        pids_unlimited: bool | Omit | None
        if isinstance(self.pids_unlimited, Omit):
            pids_unlimited = OMIT
        else:
            pids_unlimited = self.pids_unlimited

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "memory_events": memory_events,
                "pressure": pressure,
            }
        )
        if cpu_max is not OMIT:
            field_dict["cpu_max"] = cpu_max
        if cpu_periods_total is not OMIT:
            field_dict["cpu_periods_total"] = cpu_periods_total
        if cpu_system_usec is not OMIT:
            field_dict["cpu_system_usec"] = cpu_system_usec
        if cpu_throttled_periods_total is not OMIT:
            field_dict["cpu_throttled_periods_total"] = cpu_throttled_periods_total
        if cpu_throttled_usec is not OMIT:
            field_dict["cpu_throttled_usec"] = cpu_throttled_usec
        if cpu_usage_usec is not OMIT:
            field_dict["cpu_usage_usec"] = cpu_usage_usec
        if cpu_user_usec is not OMIT:
            field_dict["cpu_user_usec"] = cpu_user_usec
        if io is not OMIT:
            field_dict["io"] = io
        if memory_current_bytes is not OMIT:
            field_dict["memory_current_bytes"] = memory_current_bytes
        if memory_max is not OMIT:
            field_dict["memory_max"] = memory_max
        if pids_current is not OMIT:
            field_dict["pids_current"] = pids_current
        if pids_limit is not OMIT:
            field_dict["pids_limit"] = pids_limit
        if pids_unlimited is not OMIT:
            field_dict["pids_unlimited"] = pids_unlimited

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.disk_metrics import DiskMetrics
        from ..models.limited_cpu_limit import LimitedCpuLimit
        from ..models.limited_memory_limit import LimitedMemoryLimit
        from ..models.memory_events import MemoryEvents
        from ..models.pressures import Pressures
        from ..models.unlimited_cpu_limit import UnlimitedCpuLimit
        from ..models.unlimited_memory_limit import UnlimitedMemoryLimit

        d = dict(src_dict)
        memory_events = MemoryEvents.from_dict(d.pop("memory_events"))

        pressure = Pressures.from_dict(d.pop("pressure"))

        def _parse_cpu_max(data: object) -> LimitedCpuLimit | UnlimitedCpuLimit | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "2dbe88c7f3f8")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_cpu_limit_type_0 = UnlimitedCpuLimit.from_dict(data)

                return componentsschemas_cpu_limit_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_cpu_limit_type_1 = LimitedCpuLimit.from_dict(data)

                return componentsschemas_cpu_limit_type_1
            raise ValueError("Value does not match its Service union branch")

        cpu_max = _parse_cpu_max(d.pop("cpu_max", OMIT))

        def _parse_cpu_periods_total(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_periods_total = _parse_cpu_periods_total(d.pop("cpu_periods_total", OMIT))

        def _parse_cpu_system_usec(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_system_usec = _parse_cpu_system_usec(d.pop("cpu_system_usec", OMIT))

        def _parse_cpu_throttled_periods_total(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_throttled_periods_total = _parse_cpu_throttled_periods_total(d.pop("cpu_throttled_periods_total", OMIT))

        def _parse_cpu_throttled_usec(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_throttled_usec = _parse_cpu_throttled_usec(d.pop("cpu_throttled_usec", OMIT))

        def _parse_cpu_usage_usec(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_usage_usec = _parse_cpu_usage_usec(d.pop("cpu_usage_usec", OMIT))

        def _parse_cpu_user_usec(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cpu_user_usec = _parse_cpu_user_usec(d.pop("cpu_user_usec", OMIT))

        def _parse_io(data: object) -> DiskMetrics | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            io_type_0 = DiskMetrics.from_dict(data)

            return io_type_0

        io = _parse_io(d.pop("io", OMIT))

        def _parse_memory_current_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_current_bytes = _parse_memory_current_bytes(d.pop("memory_current_bytes", OMIT))

        def _parse_memory_max(data: object) -> LimitedMemoryLimit | UnlimitedMemoryLimit | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "0fd5c4171587")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_memory_limit_type_0 = UnlimitedMemoryLimit.from_dict(data)

                return componentsschemas_memory_limit_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_memory_limit_type_1 = LimitedMemoryLimit.from_dict(data)

                return componentsschemas_memory_limit_type_1
            raise ValueError("Value does not match its Service union branch")

        memory_max = _parse_memory_max(d.pop("memory_max", OMIT))

        def _parse_pids_current(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        pids_current = _parse_pids_current(d.pop("pids_current", OMIT))

        def _parse_pids_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        pids_limit = _parse_pids_limit(d.pop("pids_limit", OMIT))

        def _parse_pids_unlimited(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        pids_unlimited = _parse_pids_unlimited(d.pop("pids_unlimited", OMIT))

        cgroup_metrics = cls(
            memory_events=memory_events,
            pressure=pressure,
            cpu_max=cpu_max,
            cpu_periods_total=cpu_periods_total,
            cpu_system_usec=cpu_system_usec,
            cpu_throttled_periods_total=cpu_throttled_periods_total,
            cpu_throttled_usec=cpu_throttled_usec,
            cpu_usage_usec=cpu_usage_usec,
            cpu_user_usec=cpu_user_usec,
            io=io,
            memory_current_bytes=memory_current_bytes,
            memory_max=memory_max,
            pids_current=pids_current,
            pids_limit=pids_limit,
            pids_unlimited=pids_unlimited,
        )

        cgroup_metrics.additional_properties = d
        return cgroup_metrics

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
