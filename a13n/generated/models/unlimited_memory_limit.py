from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="UnlimitedMemoryLimit")


@_attrs_define(repr=False)
class UnlimitedMemoryLimit:
    """
    Attributes:
        kind (Literal['unlimited']):
    """

    kind: Literal["unlimited"]

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "unlimited" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["unlimited"], kind)

        unlimited_memory_limit = cls(
            kind=kind,
        )

        return unlimited_memory_limit
