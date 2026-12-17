from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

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
        tool_prefix (bool | None | str | Omit):
        tool_prefix_explicit (bool | None | Omit):
        tools (list[str] | None | Omit):
    """

    connection_id: str
    permission: Literal["inherit"] | ToolPermissionMode | Omit = OMIT
    permissions: ConnectionSelectionPermissions | Omit = OMIT
    tool_prefix: bool | str | Omit | None = OMIT
    tool_prefix_explicit: bool | Omit | None = OMIT
    tools: list[str] | Omit | None = OMIT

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

        tool_prefix: bool | str | Omit | None
        if isinstance(self.tool_prefix, Omit):
            tool_prefix = OMIT
        else:
            tool_prefix = self.tool_prefix

        tool_prefix_explicit: bool | Omit | None
        if isinstance(self.tool_prefix_explicit, Omit):
            tool_prefix_explicit = OMIT
        else:
            tool_prefix_explicit = self.tool_prefix_explicit

        tools: list[str] | Omit | None
        if isinstance(self.tools, Omit):
            tools = OMIT
        elif isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
            }
        )
        if permission is not OMIT:
            field_dict["permission"] = permission
        if permissions is not OMIT:
            field_dict["permissions"] = permissions
        if tool_prefix is not OMIT:
            field_dict["tool_prefix"] = tool_prefix
        if tool_prefix_explicit is not OMIT:
            field_dict["tool_prefix_explicit"] = tool_prefix_explicit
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

        permission = _parse_permission(d.pop("permission", OMIT))

        _permissions = d.pop("permissions", OMIT)
        permissions: ConnectionSelectionPermissions | Omit
        if isinstance(_permissions, Omit):
            permissions = OMIT
        else:
            permissions = ConnectionSelectionPermissions.from_dict(_permissions)

        def _parse_tool_prefix(data: object) -> bool | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "949e91169ac1")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                return cast(bool, data)
            raise ValueError("Value does not match its Service union branch")

        tool_prefix = _parse_tool_prefix(d.pop("tool_prefix", OMIT))

        def _parse_tool_prefix_explicit(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        tool_prefix_explicit = _parse_tool_prefix_explicit(d.pop("tool_prefix_explicit", OMIT))

        def _parse_tools(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, list):
                raise ValueError("Value does not match its Service union branch")
            tools_type_0 = cast(list[str], data)

            return tools_type_0

        tools = _parse_tools(d.pop("tools", OMIT))

        connection_selection = cls(
            connection_id=connection_id,
            permission=permission,
            permissions=permissions,
            tool_prefix=tool_prefix,
            tool_prefix_explicit=tool_prefix_explicit,
            tools=tools,
        )

        return connection_selection
