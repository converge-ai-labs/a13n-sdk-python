from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.dashboard_config_refresh_seconds import DashboardConfigRefreshSeconds
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.panel import Panel


T = TypeVar("T", bound="DashboardConfig")


@_attrs_define(repr=False)
class DashboardConfig:
    """
    Attributes:
        panels (list[Panel] | Omit):
        range_seconds (int | Omit):
        refresh_seconds (DashboardConfigRefreshSeconds | Omit):
        schema_version (Literal[1] | Omit):
    """

    panels: list[Panel] | Omit = OMIT
    range_seconds: int | Omit = OMIT
    refresh_seconds: DashboardConfigRefreshSeconds | Omit = OMIT
    schema_version: Literal[1] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        panels: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.panels, Omit):
            panels = []
            for panels_item_data in self.panels:
                panels_item = panels_item_data.to_dict()
                panels.append(panels_item)

        range_seconds = self.range_seconds

        refresh_seconds: int | Omit = OMIT
        if not isinstance(self.refresh_seconds, Omit):
            refresh_seconds = self.refresh_seconds.value

        schema_version = self.schema_version

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if panels is not OMIT:
            field_dict["panels"] = panels
        if range_seconds is not OMIT:
            field_dict["range_seconds"] = range_seconds
        if refresh_seconds is not OMIT:
            field_dict["refresh_seconds"] = refresh_seconds
        if schema_version is not OMIT:
            field_dict["schema_version"] = schema_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.panel import Panel

        d = dict(src_dict)
        _panels = d.pop("panels", OMIT)
        panels: list[Panel] | Omit = OMIT
        if _panels is not OMIT:
            panels = []
            for panels_item_data in _panels:
                panels_item = Panel.from_dict(panels_item_data)

                panels.append(panels_item)

        range_seconds = d.pop("range_seconds", OMIT)

        _refresh_seconds = d.pop("refresh_seconds", OMIT)
        refresh_seconds: DashboardConfigRefreshSeconds | Omit
        if isinstance(_refresh_seconds, Omit):
            refresh_seconds = OMIT
        else:
            refresh_seconds = DashboardConfigRefreshSeconds(_refresh_seconds)

        schema_version = d.pop("schema_version", OMIT)
        if not isinstance(schema_version, Omit) and (schema_version != 1 or type(schema_version) is not int):
            raise ValueError("schema_version does not match its Service const")
        schema_version = cast(Literal[1] | Omit, schema_version)

        dashboard_config = cls(
            panels=panels,
            range_seconds=range_seconds,
            refresh_seconds=refresh_seconds,
            schema_version=schema_version,
        )

        return dashboard_config
