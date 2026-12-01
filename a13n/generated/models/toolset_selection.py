from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.toolset_selection_config import ToolsetSelectionConfig
    from ..models.toolset_selection_tools import ToolsetSelectionTools


T = TypeVar("T", bound="ToolsetSelection")


@_attrs_define(repr=False)
class ToolsetSelection:
    """
    Attributes:
        config (ToolsetSelectionConfig | Omit):
        enabled (bool | Omit):
        tools (ToolsetSelectionTools | Omit):
    """

    config: ToolsetSelectionConfig | Omit = OMIT
    enabled: bool | Omit = OMIT
    tools: ToolsetSelectionTools | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        enabled = self.enabled

        tools: dict[str, Any] | Omit = OMIT
        if not isinstance(self.tools, Omit):
            tools = self.tools.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if tools is not OMIT:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.toolset_selection_config import ToolsetSelectionConfig
        from ..models.toolset_selection_tools import ToolsetSelectionTools

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: ToolsetSelectionConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = ToolsetSelectionConfig.from_dict(_config)

        enabled = d.pop("enabled", OMIT)

        _tools = d.pop("tools", OMIT)
        tools: ToolsetSelectionTools | Omit
        if isinstance(_tools, Omit):
            tools = OMIT
        else:
            tools = ToolsetSelectionTools.from_dict(_tools)

        toolset_selection = cls(
            config=config,
            enabled=enabled,
            tools=tools,
        )

        return toolset_selection
