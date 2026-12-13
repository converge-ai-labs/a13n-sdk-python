from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AnyChangeTrigger")


@_attrs_define(repr=False)
class AnyChangeTrigger:
    """
    Attributes:
        type_ (Literal['any_change'] | Omit):
    """

    type_: Literal["any_change"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not OMIT:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type", OMIT)
        if not isinstance(type_, Omit) and (type_ != "any_change" or type(type_) is not str):
            raise ValueError("type does not match its Service const")
        type_ = cast(Literal["any_change"] | Omit, type_)

        any_change_trigger = cls(
            type_=type_,
        )

        return any_change_trigger
