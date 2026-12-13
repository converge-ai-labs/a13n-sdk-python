from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tool_permission_mode import ToolPermissionMode

T = TypeVar("T", bound="ConnectionSelectionPermissions")


@_attrs_define(repr=False)
class ConnectionSelectionPermissions:
    additional_properties: dict[str, Literal["inherit"] | ToolPermissionMode] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, ToolPermissionMode):
                field_dict[prop_name] = prop.value
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_selection_permissions = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> Literal["inherit"] | ToolPermissionMode:
                from a13n._union import choose_union

                branch = choose_union(data, "92d4527f5837")
                if branch == 0:
                    if not isinstance(data, str):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_tool_permission_setting_type_0 = ToolPermissionMode(data)

                    return componentsschemas_tool_permission_setting_type_0
                if branch == 1:
                    componentsschemas_tool_permission_setting_type_1 = data
                    if (
                        componentsschemas_tool_permission_setting_type_1 != "inherit"
                        or type(componentsschemas_tool_permission_setting_type_1) is not str
                    ):
                        raise ValueError(
                            "/components/schemas/ToolPermissionSetting_type_1 does not match its Service const"
                        )
                    componentsschemas_tool_permission_setting_type_1 = cast(
                        Literal["inherit"], componentsschemas_tool_permission_setting_type_1
                    )
                    return componentsschemas_tool_permission_setting_type_1
                raise ValueError("Value does not match its Service union branch")

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        connection_selection_permissions.additional_properties = additional_properties
        return connection_selection_permissions

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Literal["inherit"] | ToolPermissionMode:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Literal["inherit"] | ToolPermissionMode) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
