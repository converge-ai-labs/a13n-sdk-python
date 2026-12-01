from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tool_permission_mode import ToolPermissionMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.connection_selection_permissions import ConnectionSelectionPermissions


T = TypeVar("T", bound="ConnectionSelection")


@_attrs_define(repr=False)
class ConnectionSelection:
    """An agent's selected tools and permissions.

    Attributes:
        connection_id (str):
        permission (Literal['inherit'] | ToolPermissionMode | Omit):
        permissions (ConnectionSelectionPermissions | Omit):
        tools (list[str] | None | Omit):
    """

    connection_id: str
    permission: Literal["inherit"] | ToolPermissionMode | Omit = OMIT
    permissions: ConnectionSelectionPermissions | Omit = OMIT
    tools: list[str] | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        permission: Literal["inherit"] | str | Omit
        if isinstance(self.permission, Omit):
            permission = OMIT
        elif isinstance(self.permission, ToolPermissionMode):
            permission = self.permission.value
        else:
            permission = self.permission

        permissions: dict[str, Any] | Omit = OMIT
        if not isinstance(self.permissions, Omit):
            permissions = self.permissions.to_dict()

        tools: list[str] | Omit | None
        if isinstance(self.tools, Omit):
            tools = OMIT
        elif isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection_id": connection_id,
            }
        )
        if permission is not OMIT:
            field_dict["permission"] = permission
        if permissions is not OMIT:
            field_dict["permissions"] = permissions
        if tools is not OMIT:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_selection_permissions import ConnectionSelectionPermissions

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        def _parse_permission(data: object) -> Literal["inherit"] | ToolPermissionMode | Omit:
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_tool_permission_setting_type_0 = ToolPermissionMode(data)

                return componentsschemas_tool_permission_setting_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            componentsschemas_tool_permission_setting_type_1 = cast(Literal["inherit"], data)
            if componentsschemas_tool_permission_setting_type_1 != "inherit":
                raise ValueError(
                    f"/components/schemas/ToolPermissionSetting_type_1 must match const 'inherit', got '{componentsschemas_tool_permission_setting_type_1}'"
                )
            return componentsschemas_tool_permission_setting_type_1

        permission = _parse_permission(d.pop("permission", OMIT))

        _permissions = d.pop("permissions", OMIT)
        permissions: ConnectionSelectionPermissions | Omit
        if isinstance(_permissions, Omit):
            permissions = OMIT
        else:
            permissions = ConnectionSelectionPermissions.from_dict(_permissions)

        def _parse_tools(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = cast(list[str], data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        tools = _parse_tools(d.pop("tools", OMIT))

        connection_selection = cls(
            connection_id=connection_id,
            permission=permission,
            permissions=permissions,
            tools=tools,
        )

        connection_selection.additional_properties = d
        return connection_selection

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
