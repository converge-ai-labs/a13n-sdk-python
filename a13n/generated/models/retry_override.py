from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="RetryOverride")


@_attrs_define(repr=False)
class RetryOverride:
    """
    Attributes:
        output (int | None | Omit):
        tools (int | None | Omit):
    """

    output: int | Omit | None = OMIT
    tools: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        output: int | Omit | None
        if isinstance(self.output, Omit):
            output = OMIT
        else:
            output = self.output

        tools: int | Omit | None
        if isinstance(self.tools, Omit):
            tools = OMIT
        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if output is not OMIT:
            field_dict["output"] = output
        if tools is not OMIT:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_output(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        output = _parse_output(d.pop("output", OMIT))

        def _parse_tools(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        tools = _parse_tools(d.pop("tools", OMIT))

        retry_override = cls(
            output=output,
            tools=tools,
        )

        return retry_override
