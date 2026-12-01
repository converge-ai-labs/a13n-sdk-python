from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.dashboard_config import DashboardConfig


T = TypeVar("T", bound="DashboardUpdate")


@_attrs_define(repr=False)
class DashboardUpdate:
    """
    Attributes:
        config (DashboardConfig | None | Omit):
        name (None | str | Omit):
    """

    config: DashboardConfig | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_config import DashboardConfig

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, DashboardConfig):
            config = self.config.to_dict()
        else:
            config = self.config

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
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

        def _parse_config(data: object) -> DashboardConfig | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = DashboardConfig.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DashboardConfig | Omit | None, data)

        config = _parse_config(d.pop("config", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        dashboard_update = cls(
            config=config,
            name=name,
        )

        return dashboard_update
