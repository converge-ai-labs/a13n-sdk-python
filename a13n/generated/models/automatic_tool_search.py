from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.builtin_toolset_key import BuiltinToolsetKey
from ..types import OMIT, Omit

T = TypeVar("T", bound="AutomaticToolSearch")


@_attrs_define(repr=False)
class AutomaticToolSearch:
    """Select Service-owned sources for on-demand discovery.

    Attributes:
        capabilities (list[BuiltinToolsetKey] | Omit):
        connections (bool | Omit):
        exclude_connections (list[str] | Omit):
        exclude_platform (bool | Omit):
    """

    capabilities: list[BuiltinToolsetKey] | Omit = OMIT
    connections: bool | Omit = OMIT
    exclude_connections: list[str] | Omit = OMIT
    exclude_platform: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        capabilities: list[str] | Omit = OMIT
        if not isinstance(self.capabilities, Omit):
            capabilities = []
            for capabilities_item_data in self.capabilities:
                capabilities_item = capabilities_item_data.value
                capabilities.append(capabilities_item)

        connections = self.connections

        exclude_connections: list[str] | Omit = OMIT
        if not isinstance(self.exclude_connections, Omit):
            exclude_connections = self.exclude_connections

        exclude_platform = self.exclude_platform

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if capabilities is not OMIT:
            field_dict["capabilities"] = capabilities
        if connections is not OMIT:
            field_dict["connections"] = connections
        if exclude_connections is not OMIT:
            field_dict["exclude_connections"] = exclude_connections
        if exclude_platform is not OMIT:
            field_dict["exclude_platform"] = exclude_platform

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _capabilities = d.pop("capabilities", OMIT)
        capabilities: list[BuiltinToolsetKey] | Omit = OMIT
        if _capabilities is not OMIT:
            capabilities = []
            for capabilities_item_data in _capabilities:
                capabilities_item = BuiltinToolsetKey(capabilities_item_data)

                capabilities.append(capabilities_item)

        connections = d.pop("connections", OMIT)

        exclude_connections = cast(list[str], d.pop("exclude_connections", OMIT))

        exclude_platform = d.pop("exclude_platform", OMIT)

        automatic_tool_search = cls(
            capabilities=capabilities,
            connections=connections,
            exclude_connections=exclude_connections,
            exclude_platform=exclude_platform,
        )

        return automatic_tool_search
