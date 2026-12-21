from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PressureLevel")


@_attrs_define(repr=False)
class PressureLevel:
    """
    Attributes:
        avg10_percent (float):
        avg300_percent (float):
        avg60_percent (float):
        total_usec (int):
    """

    avg10_percent: float
    avg300_percent: float
    avg60_percent: float
    total_usec: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg10_percent = self.avg10_percent

        avg300_percent = self.avg300_percent

        avg60_percent = self.avg60_percent

        total_usec = self.total_usec

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "avg10_percent": avg10_percent,
                "avg300_percent": avg300_percent,
                "avg60_percent": avg60_percent,
                "total_usec": total_usec,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        avg10_percent = d.pop("avg10_percent")

        avg300_percent = d.pop("avg300_percent")

        avg60_percent = d.pop("avg60_percent")

        total_usec = d.pop("total_usec")

        pressure_level = cls(
            avg10_percent=avg10_percent,
            avg300_percent=avg300_percent,
            avg60_percent=avg60_percent,
            total_usec=total_usec,
        )

        pressure_level.additional_properties = d
        return pressure_level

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
