from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.cpu_time_seconds import CpuTimeSeconds
    from ..models.pressures import Pressures


T = TypeVar("T", bound="SystemMetrics")


@_attrs_define(repr=False)
class SystemMetrics:
    """
    Attributes:
        commit_limit_bytes (int | None | Omit):
        commit_total_bytes (int | None | Omit):
        cpu_busy_percent (float | None | Omit):
        cpu_time_seconds (CpuTimeSeconds | None | Omit):
        handle_count (int | None | Omit):
        logical_cpu_count (int | None | Omit):
        memory_available_bytes (int | None | Omit):
        memory_cache_bytes (int | None | Omit):
        memory_compressed_bytes (int | None | Omit):
        memory_total_bytes (int | None | Omit):
        memory_wired_bytes (int | None | Omit):
        pressure (None | Pressures | Omit):
        process_count (int | None | Omit):
        swap_total_bytes (int | None | Omit):
        swap_used_bytes (int | None | Omit):
        thread_count (int | None | Omit):
    """

    commit_limit_bytes: int | Omit | None = OMIT
    commit_total_bytes: int | Omit | None = OMIT
    cpu_busy_percent: float | Omit | None = OMIT
    cpu_time_seconds: CpuTimeSeconds | Omit | None = OMIT
    handle_count: int | Omit | None = OMIT
    logical_cpu_count: int | Omit | None = OMIT
    memory_available_bytes: int | Omit | None = OMIT
    memory_cache_bytes: int | Omit | None = OMIT
    memory_compressed_bytes: int | Omit | None = OMIT
    memory_total_bytes: int | Omit | None = OMIT
    memory_wired_bytes: int | Omit | None = OMIT
    pressure: Pressures | Omit | None = OMIT
    process_count: int | Omit | None = OMIT
    swap_total_bytes: int | Omit | None = OMIT
    swap_used_bytes: int | Omit | None = OMIT
    thread_count: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cpu_time_seconds import CpuTimeSeconds
        from ..models.pressures import Pressures

        commit_limit_bytes: int | Omit | None
        if isinstance(self.commit_limit_bytes, Omit):
            commit_limit_bytes = OMIT
        else:
            commit_limit_bytes = self.commit_limit_bytes

        commit_total_bytes: int | Omit | None
        if isinstance(self.commit_total_bytes, Omit):
            commit_total_bytes = OMIT
        else:
            commit_total_bytes = self.commit_total_bytes

        cpu_busy_percent: float | Omit | None
        if isinstance(self.cpu_busy_percent, Omit):
            cpu_busy_percent = OMIT
        else:
            cpu_busy_percent = self.cpu_busy_percent

        cpu_time_seconds: dict[str, Any] | Omit | None
        if isinstance(self.cpu_time_seconds, Omit):
            cpu_time_seconds = OMIT
        elif isinstance(self.cpu_time_seconds, CpuTimeSeconds):
            cpu_time_seconds = self.cpu_time_seconds.to_dict()
        else:
            cpu_time_seconds = self.cpu_time_seconds

        handle_count: int | Omit | None
        if isinstance(self.handle_count, Omit):
            handle_count = OMIT
        else:
            handle_count = self.handle_count

        logical_cpu_count: int | Omit | None
        if isinstance(self.logical_cpu_count, Omit):
            logical_cpu_count = OMIT
        else:
            logical_cpu_count = self.logical_cpu_count

        memory_available_bytes: int | Omit | None
        if isinstance(self.memory_available_bytes, Omit):
            memory_available_bytes = OMIT
        else:
            memory_available_bytes = self.memory_available_bytes

        memory_cache_bytes: int | Omit | None
        if isinstance(self.memory_cache_bytes, Omit):
            memory_cache_bytes = OMIT
        else:
            memory_cache_bytes = self.memory_cache_bytes

        memory_compressed_bytes: int | Omit | None
        if isinstance(self.memory_compressed_bytes, Omit):
            memory_compressed_bytes = OMIT
        else:
            memory_compressed_bytes = self.memory_compressed_bytes

        memory_total_bytes: int | Omit | None
        if isinstance(self.memory_total_bytes, Omit):
            memory_total_bytes = OMIT
        else:
            memory_total_bytes = self.memory_total_bytes

        memory_wired_bytes: int | Omit | None
        if isinstance(self.memory_wired_bytes, Omit):
            memory_wired_bytes = OMIT
        else:
            memory_wired_bytes = self.memory_wired_bytes

        pressure: dict[str, Any] | Omit | None
        if isinstance(self.pressure, Omit):
            pressure = OMIT
        elif isinstance(self.pressure, Pressures):
            pressure = self.pressure.to_dict()
        else:
            pressure = self.pressure

        process_count: int | Omit | None
        if isinstance(self.process_count, Omit):
            process_count = OMIT
        else:
            process_count = self.process_count

        swap_total_bytes: int | Omit | None
        if isinstance(self.swap_total_bytes, Omit):
            swap_total_bytes = OMIT
        else:
            swap_total_bytes = self.swap_total_bytes

        swap_used_bytes: int | Omit | None
        if isinstance(self.swap_used_bytes, Omit):
            swap_used_bytes = OMIT
        else:
            swap_used_bytes = self.swap_used_bytes

        thread_count: int | Omit | None
        if isinstance(self.thread_count, Omit):
            thread_count = OMIT
        else:
            thread_count = self.thread_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if commit_limit_bytes is not OMIT:
            field_dict["commit_limit_bytes"] = commit_limit_bytes
        if commit_total_bytes is not OMIT:
            field_dict["commit_total_bytes"] = commit_total_bytes
        if cpu_busy_percent is not OMIT:
            field_dict["cpu_busy_percent"] = cpu_busy_percent
        if cpu_time_seconds is not OMIT:
            field_dict["cpu_time_seconds"] = cpu_time_seconds
        if handle_count is not OMIT:
            field_dict["handle_count"] = handle_count
        if logical_cpu_count is not OMIT:
            field_dict["logical_cpu_count"] = logical_cpu_count
        if memory_available_bytes is not OMIT:
            field_dict["memory_available_bytes"] = memory_available_bytes
        if memory_cache_bytes is not OMIT:
            field_dict["memory_cache_bytes"] = memory_cache_bytes
        if memory_compressed_bytes is not OMIT:
            field_dict["memory_compressed_bytes"] = memory_compressed_bytes
        if memory_total_bytes is not OMIT:
            field_dict["memory_total_bytes"] = memory_total_bytes
        if memory_wired_bytes is not OMIT:
            field_dict["memory_wired_bytes"] = memory_wired_bytes
        if pressure is not OMIT:
            field_dict["pressure"] = pressure
        if process_count is not OMIT:
            field_dict["process_count"] = process_count
        if swap_total_bytes is not OMIT:
            field_dict["swap_total_bytes"] = swap_total_bytes
        if swap_used_bytes is not OMIT:
            field_dict["swap_used_bytes"] = swap_used_bytes
        if thread_count is not OMIT:
            field_dict["thread_count"] = thread_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cpu_time_seconds import CpuTimeSeconds
        from ..models.pressures import Pressures

        d = dict(src_dict)

        def _parse_commit_limit_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        commit_limit_bytes = _parse_commit_limit_bytes(d.pop("commit_limit_bytes", OMIT))

        def _parse_commit_total_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        commit_total_bytes = _parse_commit_total_bytes(d.pop("commit_total_bytes", OMIT))

        def _parse_cpu_busy_percent(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        cpu_busy_percent = _parse_cpu_busy_percent(d.pop("cpu_busy_percent", OMIT))

        def _parse_cpu_time_seconds(data: object) -> CpuTimeSeconds | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            cpu_time_seconds_type_0 = CpuTimeSeconds.from_dict(data)

            return cpu_time_seconds_type_0

        cpu_time_seconds = _parse_cpu_time_seconds(d.pop("cpu_time_seconds", OMIT))

        def _parse_handle_count(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        handle_count = _parse_handle_count(d.pop("handle_count", OMIT))

        def _parse_logical_cpu_count(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        logical_cpu_count = _parse_logical_cpu_count(d.pop("logical_cpu_count", OMIT))

        def _parse_memory_available_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_available_bytes = _parse_memory_available_bytes(d.pop("memory_available_bytes", OMIT))

        def _parse_memory_cache_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_cache_bytes = _parse_memory_cache_bytes(d.pop("memory_cache_bytes", OMIT))

        def _parse_memory_compressed_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_compressed_bytes = _parse_memory_compressed_bytes(d.pop("memory_compressed_bytes", OMIT))

        def _parse_memory_total_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_total_bytes = _parse_memory_total_bytes(d.pop("memory_total_bytes", OMIT))

        def _parse_memory_wired_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        memory_wired_bytes = _parse_memory_wired_bytes(d.pop("memory_wired_bytes", OMIT))

        def _parse_pressure(data: object) -> Pressures | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            pressure_type_0 = Pressures.from_dict(data)

            return pressure_type_0

        pressure = _parse_pressure(d.pop("pressure", OMIT))

        def _parse_process_count(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        process_count = _parse_process_count(d.pop("process_count", OMIT))

        def _parse_swap_total_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        swap_total_bytes = _parse_swap_total_bytes(d.pop("swap_total_bytes", OMIT))

        def _parse_swap_used_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        swap_used_bytes = _parse_swap_used_bytes(d.pop("swap_used_bytes", OMIT))

        def _parse_thread_count(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        thread_count = _parse_thread_count(d.pop("thread_count", OMIT))

        system_metrics = cls(
            commit_limit_bytes=commit_limit_bytes,
            commit_total_bytes=commit_total_bytes,
            cpu_busy_percent=cpu_busy_percent,
            cpu_time_seconds=cpu_time_seconds,
            handle_count=handle_count,
            logical_cpu_count=logical_cpu_count,
            memory_available_bytes=memory_available_bytes,
            memory_cache_bytes=memory_cache_bytes,
            memory_compressed_bytes=memory_compressed_bytes,
            memory_total_bytes=memory_total_bytes,
            memory_wired_bytes=memory_wired_bytes,
            pressure=pressure,
            process_count=process_count,
            swap_total_bytes=swap_total_bytes,
            swap_used_bytes=swap_used_bytes,
            thread_count=thread_count,
        )

        system_metrics.additional_properties = d
        return system_metrics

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
