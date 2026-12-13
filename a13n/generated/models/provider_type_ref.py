from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.provider_kind import ProviderKind

T = TypeVar("T", bound="ProviderTypeRef")


@_attrs_define(repr=False)
class ProviderTypeRef:
    """Public identity of a Provider definition, without its schemas or callbacks.

    Attributes:
        kind (ProviderKind):
        type_ (str):
    """

    kind: ProviderKind
    type_: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ProviderKind(d.pop("kind"))

        type_ = d.pop("type")

        provider_type_ref = cls(
            kind=kind,
            type_=type_,
        )

        return provider_type_ref
