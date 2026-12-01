from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.guide_module import GuideModule
from ..models.system_preset import SystemPreset
from ..types import OMIT, Omit

T = TypeVar("T", bound="FileMemoryGuidance")


@_attrs_define(repr=False)
class FileMemoryGuidance:
    """
    Attributes:
        custom (str | Omit):
        modules (list[GuideModule] | None | Omit):
        system_override (None | str | Omit):
        system_preset (SystemPreset | Omit):
        timezone (str | Omit):
    """

    custom: str | Omit = OMIT
    modules: list[GuideModule] | Omit | None = OMIT
    system_override: str | Omit | None = OMIT
    system_preset: SystemPreset | Omit = OMIT
    timezone: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        custom = self.custom

        modules: list[str] | Omit | None
        if isinstance(self.modules, Omit):
            modules = OMIT
        elif isinstance(self.modules, list):
            modules = []
            for modules_type_0_item_data in self.modules:
                modules_type_0_item = modules_type_0_item_data.value
                modules.append(modules_type_0_item)

        else:
            modules = self.modules

        system_override: str | Omit | None
        if isinstance(self.system_override, Omit):
            system_override = OMIT
        else:
            system_override = self.system_override

        system_preset: str | Omit = OMIT
        if not isinstance(self.system_preset, Omit):
            system_preset = self.system_preset.value

        timezone = self.timezone

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if custom is not OMIT:
            field_dict["custom"] = custom
        if modules is not OMIT:
            field_dict["modules"] = modules
        if system_override is not OMIT:
            field_dict["system_override"] = system_override
        if system_preset is not OMIT:
            field_dict["system_preset"] = system_preset
        if timezone is not OMIT:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        custom = d.pop("custom", OMIT)

        def _parse_modules(data: object) -> list[GuideModule] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                modules_type_0 = []
                _modules_type_0 = data
                for modules_type_0_item_data in _modules_type_0:
                    modules_type_0_item = GuideModule(modules_type_0_item_data)

                    modules_type_0.append(modules_type_0_item)

                return modules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GuideModule] | Omit | None, data)

        modules = _parse_modules(d.pop("modules", OMIT))

        def _parse_system_override(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        system_override = _parse_system_override(d.pop("system_override", OMIT))

        _system_preset = d.pop("system_preset", OMIT)
        system_preset: SystemPreset | Omit
        if isinstance(_system_preset, Omit):
            system_preset = OMIT
        else:
            system_preset = SystemPreset(_system_preset)

        timezone = d.pop("timezone", OMIT)

        file_memory_guidance = cls(
            custom=custom,
            modules=modules,
            system_override=system_override,
            system_preset=system_preset,
            timezone=timezone,
        )

        return file_memory_guidance
