from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.builtin_toolset_key import BuiltinToolsetKey
from ..models.platform_group import PlatformGroup
from ..types import OMIT, Omit

T = TypeVar("T", bound="ToolSearchGroup")


@_attrs_define(repr=False)
class ToolSearchGroup:
    """
    Attributes:
        description (str):
        capabilities (list[BuiltinToolsetKey] | Omit):
        connections (list[str] | Omit):
        platform (bool | Omit):
        platform_groups (list[PlatformGroup] | Omit):
        plugins (list[str] | Omit):
    """

    description: str
    capabilities: list[BuiltinToolsetKey] | Omit = OMIT
    connections: list[str] | Omit = OMIT
    platform: bool | Omit = OMIT
    platform_groups: list[PlatformGroup] | Omit = OMIT
    plugins: list[str] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        capabilities: list[str] | Omit = OMIT
        if not isinstance(self.capabilities, Omit):
            capabilities = []
            for capabilities_item_data in self.capabilities:
                capabilities_item = capabilities_item_data.value
                capabilities.append(capabilities_item)

        connections: list[str] | Omit = OMIT
        if not isinstance(self.connections, Omit):
            connections = self.connections

        platform = self.platform

        platform_groups: list[str] | Omit = OMIT
        if not isinstance(self.platform_groups, Omit):
            platform_groups = []
            for platform_groups_item_data in self.platform_groups:
                platform_groups_item = platform_groups_item_data.value
                platform_groups.append(platform_groups_item)

        plugins: list[str] | Omit = OMIT
        if not isinstance(self.plugins, Omit):
            plugins = self.plugins

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
            }
        )
        if capabilities is not OMIT:
            field_dict["capabilities"] = capabilities
        if connections is not OMIT:
            field_dict["connections"] = connections
        if platform is not OMIT:
            field_dict["platform"] = platform
        if platform_groups is not OMIT:
            field_dict["platform_groups"] = platform_groups
        if plugins is not OMIT:
            field_dict["plugins"] = plugins

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        _capabilities = d.pop("capabilities", OMIT)
        capabilities: list[BuiltinToolsetKey] | Omit = OMIT
        if _capabilities is not OMIT:
            capabilities = []
            for capabilities_item_data in _capabilities:
                capabilities_item = BuiltinToolsetKey(capabilities_item_data)

                capabilities.append(capabilities_item)

        connections = cast(list[str], d.pop("connections", OMIT))

        platform = d.pop("platform", OMIT)

        _platform_groups = d.pop("platform_groups", OMIT)
        platform_groups: list[PlatformGroup] | Omit = OMIT
        if _platform_groups is not OMIT:
            platform_groups = []
            for platform_groups_item_data in _platform_groups:
                platform_groups_item = PlatformGroup(platform_groups_item_data)

                platform_groups.append(platform_groups_item)

        plugins = cast(list[str], d.pop("plugins", OMIT))

        tool_search_group = cls(
            description=description,
            capabilities=capabilities,
            connections=connections,
            platform=platform,
            platform_groups=platform_groups,
            plugins=plugins,
        )

        return tool_search_group
