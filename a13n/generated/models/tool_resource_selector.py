from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.web_operation import WebOperation

T = TypeVar("T", bound="ToolResourceSelector")


@_attrs_define(repr=False)
class ToolResourceSelector:
    """The resource a tool needs before it can be enabled.

    Attributes:
        kind (Literal['web_provider']):
        operation (WebOperation):
    """

    kind: Literal["web_provider"]
    operation: WebOperation

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        operation = self.operation.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "operation": operation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "web_provider" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["web_provider"], kind)

        operation = WebOperation(d.pop("operation"))

        tool_resource_selector = cls(
            kind=kind,
            operation=operation,
        )

        return tool_resource_selector
