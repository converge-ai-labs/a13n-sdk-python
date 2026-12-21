from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LimitedCpuLimit")


@_attrs_define(repr=False)
class LimitedCpuLimit:
    """
    Attributes:
        kind (Literal['limited']):
        period_usec (int):
        quota_usec (int):
    """

    kind: Literal["limited"]
    period_usec: int
    quota_usec: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        period_usec = self.period_usec

        quota_usec = self.quota_usec

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "period_usec": period_usec,
                "quota_usec": quota_usec,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "limited" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["limited"], kind)

        period_usec = d.pop("period_usec")

        quota_usec = d.pop("quota_usec")

        limited_cpu_limit = cls(
            kind=kind,
            period_usec=period_usec,
            quota_usec=quota_usec,
        )

        limited_cpu_limit.additional_properties = d
        return limited_cpu_limit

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
