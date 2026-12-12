from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.dashboard_config import DashboardConfig


T = TypeVar("T", bound="DashboardUpdate")


@_attrs_define(repr=False)
class DashboardUpdate:
    """
    Attributes:
        config (DashboardConfig | Omit):
        name (str | Omit):
    """

    config: DashboardConfig | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_config import DashboardConfig

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: DashboardConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = DashboardConfig.from_dict(_config)

        name = d.pop("name", OMIT)

        dashboard_update = cls(
            config=config,
            name=name,
        )

        return dashboard_update
