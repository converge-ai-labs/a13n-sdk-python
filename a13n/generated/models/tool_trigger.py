from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ToolTrigger")


@_attrs_define(repr=False)
class ToolTrigger:
    """Match an exact stable tool ID or an explicit namespace prefix.

    Attributes:
        kind (Literal['tool']):
        tool_id (str):
    """

    kind: Literal["tool"]
    tool_id: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        tool_id = self.tool_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "tool_id": tool_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "tool" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["tool"], kind)

        tool_id = d.pop("tool_id")

        tool_trigger = cls(
            kind=kind,
            tool_id=tool_id,
        )

        return tool_trigger
