from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_action import EnvironmentAction
from ..types import OMIT, Omit

T = TypeVar("T", bound="EnvironmentPermissionSetOutput")


@_attrs_define(repr=False)
class EnvironmentPermissionSetOutput:
    """
    Attributes:
        operations (list[EnvironmentAction] | Omit):
    """

    operations: list[EnvironmentAction] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operations: list[str] | Omit = OMIT
        if not isinstance(self.operations, Omit):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.value
                operations.append(operations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if operations is not OMIT:
            field_dict["operations"] = operations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _operations = d.pop("operations", OMIT)
        operations: list[EnvironmentAction] | Omit = OMIT
        if _operations is not OMIT:
            operations = []
            for operations_item_data in _operations:
                operations_item = EnvironmentAction(operations_item_data)

                operations.append(operations_item)

        environment_permission_set_output = cls(
            operations=operations,
        )

        environment_permission_set_output.additional_properties = d
        return environment_permission_set_output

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
