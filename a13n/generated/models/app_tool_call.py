from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.app_tool_call_arguments import AppToolCallArguments


T = TypeVar("T", bound="AppToolCall")


@_attrs_define(repr=False)
class AppToolCall:
    """
    Attributes:
        name (str):
        arguments (AppToolCallArguments | Omit):
    """

    name: str
    arguments: AppToolCallArguments | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        arguments: dict[str, Any] | Omit = OMIT
        if not isinstance(self.arguments, Omit):
            arguments = self.arguments.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if arguments is not OMIT:
            field_dict["arguments"] = arguments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_tool_call_arguments import AppToolCallArguments

        d = dict(src_dict)
        name = d.pop("name")

        _arguments = d.pop("arguments", OMIT)
        arguments: AppToolCallArguments | Omit
        if isinstance(_arguments, Omit):
            arguments = OMIT
        else:
            arguments = AppToolCallArguments.from_dict(_arguments)

        app_tool_call = cls(
            name=name,
            arguments=arguments,
        )

        return app_tool_call
