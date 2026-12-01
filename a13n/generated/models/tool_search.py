from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.automatic_tool_search import AutomaticToolSearch
    from ..models.tool_search_config import ToolSearchConfig
    from ..models.tool_search_groups import ToolSearchGroups


T = TypeVar("T", bound="ToolSearch")


@_attrs_define(repr=False)
class ToolSearch:
    """Presentation of already-selected sources, composed by Harness once per agent.

    Attributes:
        automatic (AutomaticToolSearch | None | Omit):
        config (ToolSearchConfig | Omit): Names and bounded discovery settings for one Agent's proxy surface.
        groups (ToolSearchGroups | Omit):
    """

    automatic: AutomaticToolSearch | Omit | None = OMIT
    config: ToolSearchConfig | Omit = OMIT
    groups: ToolSearchGroups | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.automatic_tool_search import AutomaticToolSearch

        automatic: dict[str, Any] | Omit | None
        if isinstance(self.automatic, Omit):
            automatic = OMIT
        elif isinstance(self.automatic, AutomaticToolSearch):
            automatic = self.automatic.to_dict()
        else:
            automatic = self.automatic

        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        groups: dict[str, Any] | Omit = OMIT
        if not isinstance(self.groups, Omit):
            groups = self.groups.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if automatic is not OMIT:
            field_dict["automatic"] = automatic
        if config is not OMIT:
            field_dict["config"] = config
        if groups is not OMIT:
            field_dict["groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automatic_tool_search import AutomaticToolSearch
        from ..models.tool_search_config import ToolSearchConfig
        from ..models.tool_search_groups import ToolSearchGroups

        d = dict(src_dict)

        def _parse_automatic(data: object) -> AutomaticToolSearch | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                automatic_type_0 = AutomaticToolSearch.from_dict(data)

                return automatic_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AutomaticToolSearch | Omit | None, data)

        automatic = _parse_automatic(d.pop("automatic", OMIT))

        _config = d.pop("config", OMIT)
        config: ToolSearchConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = ToolSearchConfig.from_dict(_config)

        _groups = d.pop("groups", OMIT)
        groups: ToolSearchGroups | Omit
        if isinstance(_groups, Omit):
            groups = OMIT
        else:
            groups = ToolSearchGroups.from_dict(_groups)

        tool_search = cls(
            automatic=automatic,
            config=config,
            groups=groups,
        )

        return tool_search
