from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Approve")


@_attrs_define(repr=False)
class Approve:
    """
    Attributes:
        action (Literal['approve']):
    """

    action: Literal["approve"] = _attrs_field(default="approve", kw_only=True)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")
        if action != "approve" or type(action) is not str:
            raise ValueError("action does not match its Service const")
        action = cast(Literal["approve"], action)

        approve = cls(
            action=action,
        )

        return approve
