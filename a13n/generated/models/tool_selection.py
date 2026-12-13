from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.tool_permission_mode import ToolPermissionMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.tool_selection_config import ToolSelectionConfig


T = TypeVar("T", bound="ToolSelection")


@_attrs_define(repr=False)
class ToolSelection:
    """
    Attributes:
        config (ToolSelectionConfig | Omit):
        enabled (bool | Omit):
        permission (Literal['inherit'] | ToolPermissionMode | Omit):
    """

    config: ToolSelectionConfig | Omit = OMIT
    enabled: bool | Omit = OMIT
    permission: Literal["inherit"] | ToolPermissionMode | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        enabled = self.enabled

        permission: Literal["inherit"] | str | Omit
        if isinstance(self.permission, Omit):
            permission = OMIT
        elif isinstance(self.permission, ToolPermissionMode):
            permission = self.permission.value
        else:
            permission = self.permission

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if permission is not OMIT:
            field_dict["permission"] = permission

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tool_selection_config import ToolSelectionConfig

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: ToolSelectionConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = ToolSelectionConfig.from_dict(_config)

        enabled = d.pop("enabled", OMIT)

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

        tool_selection = cls(
            config=config,
            enabled=enabled,
            permission=permission,
        )

        return tool_selection
