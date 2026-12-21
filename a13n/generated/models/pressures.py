from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.pressure import Pressure


T = TypeVar("T", bound="Pressures")


@_attrs_define(repr=False)
class Pressures:
    """
    Attributes:
        cpu (None | Pressure | Omit):
        io (None | Pressure | Omit):
        memory (None | Pressure | Omit):
    """

    cpu: Pressure | Omit | None = OMIT
    io: Pressure | Omit | None = OMIT
    memory: Pressure | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pressure import Pressure

        cpu: dict[str, Any] | Omit | None
        if isinstance(self.cpu, Omit):
            cpu = OMIT
        elif isinstance(self.cpu, Pressure):
            cpu = self.cpu.to_dict()
        else:
            cpu = self.cpu

        io: dict[str, Any] | Omit | None
        if isinstance(self.io, Omit):
            io = OMIT
        elif isinstance(self.io, Pressure):
            io = self.io.to_dict()
        else:
            io = self.io

        memory: dict[str, Any] | Omit | None
        if isinstance(self.memory, Omit):
            memory = OMIT
        elif isinstance(self.memory, Pressure):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cpu is not OMIT:
            field_dict["cpu"] = cpu
        if io is not OMIT:
            field_dict["io"] = io
        if memory is not OMIT:
            field_dict["memory"] = memory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pressure import Pressure

        d = dict(src_dict)

        def _parse_cpu(data: object) -> Pressure | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            cpu_type_0 = Pressure.from_dict(data)

            return cpu_type_0

        cpu = _parse_cpu(d.pop("cpu", OMIT))

        def _parse_io(data: object) -> Pressure | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            io_type_0 = Pressure.from_dict(data)

            return io_type_0

        io = _parse_io(d.pop("io", OMIT))

        def _parse_memory(data: object) -> Pressure | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            memory_type_0 = Pressure.from_dict(data)

            return memory_type_0

        memory = _parse_memory(d.pop("memory", OMIT))

        pressures = cls(
            cpu=cpu,
            io=io,
            memory=memory,
        )

        pressures.additional_properties = d
        return pressures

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
