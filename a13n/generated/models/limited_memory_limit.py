from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LimitedMemoryLimit")


@_attrs_define(repr=False)
class LimitedMemoryLimit:
    """
    Attributes:
        bytes_ (int):
        kind (Literal['limited']):
    """

    bytes_: int
    kind: Literal["limited"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bytes": bytes_,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        kind = d.pop("kind")
        if kind != "limited" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["limited"], kind)

        limited_memory_limit = cls(
            bytes_=bytes_,
            kind=kind,
        )

        limited_memory_limit.additional_properties = d
        return limited_memory_limit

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
