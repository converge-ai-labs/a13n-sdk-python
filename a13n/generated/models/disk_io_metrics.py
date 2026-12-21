from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="DiskIoMetrics")


@_attrs_define(repr=False)
class DiskIoMetrics:
    """
    Attributes:
        identity (str):
        busy_time_ms (int | None | Omit):
        in_progress (int | None | Omit):
        read_bytes (int | None | Omit):
        read_operations (int | None | Omit):
        read_time_ms (int | None | Omit):
        weighted_time_ms (int | None | Omit):
        write_operations (int | None | Omit):
        write_time_ms (int | None | Omit):
        written_bytes (int | None | Omit):
    """

    identity: str
    busy_time_ms: int | Omit | None = OMIT
    in_progress: int | Omit | None = OMIT
    read_bytes: int | Omit | None = OMIT
    read_operations: int | Omit | None = OMIT
    read_time_ms: int | Omit | None = OMIT
    weighted_time_ms: int | Omit | None = OMIT
    write_operations: int | Omit | None = OMIT
    write_time_ms: int | Omit | None = OMIT
    written_bytes: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity = self.identity

        busy_time_ms: int | Omit | None
        if isinstance(self.busy_time_ms, Omit):
            busy_time_ms = OMIT
        else:
            busy_time_ms = self.busy_time_ms

        in_progress: int | Omit | None
        if isinstance(self.in_progress, Omit):
            in_progress = OMIT
        else:
            in_progress = self.in_progress

        read_bytes: int | Omit | None
        if isinstance(self.read_bytes, Omit):
            read_bytes = OMIT
        else:
            read_bytes = self.read_bytes

        read_operations: int | Omit | None
        if isinstance(self.read_operations, Omit):
            read_operations = OMIT
        else:
            read_operations = self.read_operations

        read_time_ms: int | Omit | None
        if isinstance(self.read_time_ms, Omit):
            read_time_ms = OMIT
        else:
            read_time_ms = self.read_time_ms

        weighted_time_ms: int | Omit | None
        if isinstance(self.weighted_time_ms, Omit):
            weighted_time_ms = OMIT
        else:
            weighted_time_ms = self.weighted_time_ms

        write_operations: int | Omit | None
        if isinstance(self.write_operations, Omit):
            write_operations = OMIT
        else:
            write_operations = self.write_operations

        write_time_ms: int | Omit | None
        if isinstance(self.write_time_ms, Omit):
            write_time_ms = OMIT
        else:
            write_time_ms = self.write_time_ms

        written_bytes: int | Omit | None
        if isinstance(self.written_bytes, Omit):
            written_bytes = OMIT
        else:
            written_bytes = self.written_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity": identity,
            }
        )
        if busy_time_ms is not OMIT:
            field_dict["busy_time_ms"] = busy_time_ms
        if in_progress is not OMIT:
            field_dict["in_progress"] = in_progress
        if read_bytes is not OMIT:
            field_dict["read_bytes"] = read_bytes
        if read_operations is not OMIT:
            field_dict["read_operations"] = read_operations
        if read_time_ms is not OMIT:
            field_dict["read_time_ms"] = read_time_ms
        if weighted_time_ms is not OMIT:
            field_dict["weighted_time_ms"] = weighted_time_ms
        if write_operations is not OMIT:
            field_dict["write_operations"] = write_operations
        if write_time_ms is not OMIT:
            field_dict["write_time_ms"] = write_time_ms
        if written_bytes is not OMIT:
            field_dict["written_bytes"] = written_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity = d.pop("identity")

        def _parse_busy_time_ms(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        busy_time_ms = _parse_busy_time_ms(d.pop("busy_time_ms", OMIT))

        def _parse_in_progress(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        in_progress = _parse_in_progress(d.pop("in_progress", OMIT))

        def _parse_read_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        read_bytes = _parse_read_bytes(d.pop("read_bytes", OMIT))

        def _parse_read_operations(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        read_operations = _parse_read_operations(d.pop("read_operations", OMIT))

        def _parse_read_time_ms(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        read_time_ms = _parse_read_time_ms(d.pop("read_time_ms", OMIT))

        def _parse_weighted_time_ms(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        weighted_time_ms = _parse_weighted_time_ms(d.pop("weighted_time_ms", OMIT))

        def _parse_write_operations(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        write_operations = _parse_write_operations(d.pop("write_operations", OMIT))

        def _parse_write_time_ms(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        write_time_ms = _parse_write_time_ms(d.pop("write_time_ms", OMIT))

        def _parse_written_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        written_bytes = _parse_written_bytes(d.pop("written_bytes", OMIT))

        disk_io_metrics = cls(
            identity=identity,
            busy_time_ms=busy_time_ms,
            in_progress=in_progress,
            read_bytes=read_bytes,
            read_operations=read_operations,
            read_time_ms=read_time_ms,
            weighted_time_ms=weighted_time_ms,
            write_operations=write_operations,
            write_time_ms=write_time_ms,
            written_bytes=written_bytes,
        )

        disk_io_metrics.additional_properties = d
        return disk_io_metrics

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
