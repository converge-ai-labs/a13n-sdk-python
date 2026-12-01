from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.external_execution_kind import ExternalExecutionKind

if TYPE_CHECKING:
    from ..models.external_execution_view_arguments import ExternalExecutionViewArguments


T = TypeVar("T", bound="ExternalExecutionView")


@_attrs_define(repr=False)
class ExternalExecutionView:
    """
    Attributes:
        arguments (ExternalExecutionViewArguments):
        awaiting_response (bool):
        kind (ExternalExecutionKind):
    """

    arguments: ExternalExecutionViewArguments
    awaiting_response: bool
    kind: ExternalExecutionKind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arguments = self.arguments.to_dict()

        awaiting_response = self.awaiting_response

        kind = self.kind.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "arguments": arguments,
                "awaiting_response": awaiting_response,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_execution_view_arguments import ExternalExecutionViewArguments

        d = dict(src_dict)
        arguments = ExternalExecutionViewArguments.from_dict(d.pop("arguments"))

        awaiting_response = d.pop("awaiting_response")

        kind = ExternalExecutionKind(d.pop("kind"))

        external_execution_view = cls(
            arguments=arguments,
            awaiting_response=awaiting_response,
            kind=kind,
        )

        external_execution_view.additional_properties = d
        return external_execution_view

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
