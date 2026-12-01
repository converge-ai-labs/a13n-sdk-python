from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="DeviceUpdate")


@_attrs_define(repr=False)
class DeviceUpdate:
    """
    Attributes:
        enabled (bool | None | Omit):
        metrics_data_source_id (None | str | Omit):
        name (None | str | Omit):
    """

    enabled: bool | Omit | None = OMIT
    metrics_data_source_id: str | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        metrics_data_source_id: str | Omit | None
        if isinstance(self.metrics_data_source_id, Omit):
            metrics_data_source_id = OMIT
        else:
            metrics_data_source_id = self.metrics_data_source_id

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if metrics_data_source_id is not OMIT:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        def _parse_metrics_data_source_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        metrics_data_source_id = _parse_metrics_data_source_id(d.pop("metrics_data_source_id", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        device_update = cls(
            enabled=enabled,
            metrics_data_source_id=metrics_data_source_id,
            name=name,
        )

        return device_update
