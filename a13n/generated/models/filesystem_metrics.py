from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="FilesystemMetrics")


@_attrs_define(repr=False)
class FilesystemMetrics:
    """
    Attributes:
        available_bytes (int):
        free_bytes (int):
        total_bytes (int):
        available_inodes (int | None | Omit):
        free_inodes (int | None | Omit):
        total_inodes (int | None | Omit):
    """

    available_bytes: int
    free_bytes: int
    total_bytes: int
    available_inodes: int | Omit | None = OMIT
    free_inodes: int | Omit | None = OMIT
    total_inodes: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_bytes = self.available_bytes

        free_bytes = self.free_bytes

        total_bytes = self.total_bytes

        available_inodes: int | Omit | None
        if isinstance(self.available_inodes, Omit):
            available_inodes = OMIT
        else:
            available_inodes = self.available_inodes

        free_inodes: int | Omit | None
        if isinstance(self.free_inodes, Omit):
            free_inodes = OMIT
        else:
            free_inodes = self.free_inodes

        total_inodes: int | Omit | None
        if isinstance(self.total_inodes, Omit):
            total_inodes = OMIT
        else:
            total_inodes = self.total_inodes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available_bytes": available_bytes,
                "free_bytes": free_bytes,
                "total_bytes": total_bytes,
            }
        )
        if available_inodes is not OMIT:
            field_dict["available_inodes"] = available_inodes
        if free_inodes is not OMIT:
            field_dict["free_inodes"] = free_inodes
        if total_inodes is not OMIT:
            field_dict["total_inodes"] = total_inodes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_bytes = d.pop("available_bytes")

        free_bytes = d.pop("free_bytes")

        total_bytes = d.pop("total_bytes")

        def _parse_available_inodes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        available_inodes = _parse_available_inodes(d.pop("available_inodes", OMIT))

        def _parse_free_inodes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        free_inodes = _parse_free_inodes(d.pop("free_inodes", OMIT))

        def _parse_total_inodes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        total_inodes = _parse_total_inodes(d.pop("total_inodes", OMIT))

        filesystem_metrics = cls(
            available_bytes=available_bytes,
            free_bytes=free_bytes,
            total_bytes=total_bytes,
            available_inodes=available_inodes,
            free_inodes=free_inodes,
            total_inodes=total_inodes,
        )

        filesystem_metrics.additional_properties = d
        return filesystem_metrics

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
