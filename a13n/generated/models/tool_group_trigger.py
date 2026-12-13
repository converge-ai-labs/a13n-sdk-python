from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ToolGroupTrigger")


@_attrs_define(repr=False)
class ToolGroupTrigger:
    """Match a prepared tool's ToolSearch group membership.

    Attributes:
        group (str):
        kind (Literal['tool_group']):
    """

    group: str
    kind: Literal["tool_group"]

    def to_dict(self) -> dict[str, Any]:
        group = self.group

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "group": group,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        group = d.pop("group")

        kind = d.pop("kind")
        if kind != "tool_group" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["tool_group"], kind)

        tool_group_trigger = cls(
            group=group,
            kind=kind,
        )

        return tool_group_trigger
