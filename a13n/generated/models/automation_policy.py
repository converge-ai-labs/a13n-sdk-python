from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cadence import Cadence
from ..models.preset import Preset
from ..types import OMIT, Omit

T = TypeVar("T", bound="AutomationPolicy")


@_attrs_define(repr=False)
class AutomationPolicy:
    """
    Attributes:
        agent_id (None | str | Omit):
        auto_reopen (bool | Omit):
        cadence_seconds (Cadence | Omit):
        enabled (bool | Omit):
        instructions (str | Omit):
        presets (list[Preset] | Omit):
    """

    agent_id: str | Omit | None = OMIT
    auto_reopen: bool | Omit = OMIT
    cadence_seconds: Cadence | Omit = OMIT
    enabled: bool | Omit = OMIT
    instructions: str | Omit = OMIT
    presets: list[Preset] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_id: str | Omit | None
        if isinstance(self.agent_id, Omit):
            agent_id = OMIT
        else:
            agent_id = self.agent_id

        auto_reopen = self.auto_reopen

        cadence_seconds: int | Omit = OMIT
        if not isinstance(self.cadence_seconds, Omit):
            cadence_seconds = self.cadence_seconds.value

        enabled = self.enabled

        instructions = self.instructions

        presets: list[str] | Omit = OMIT
        if not isinstance(self.presets, Omit):
            presets = []
            for presets_item_data in self.presets:
                presets_item = presets_item_data.value
                presets.append(presets_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_id is not OMIT:
            field_dict["agent_id"] = agent_id
        if auto_reopen is not OMIT:
            field_dict["auto_reopen"] = auto_reopen
        if cadence_seconds is not OMIT:
            field_dict["cadence_seconds"] = cadence_seconds
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if instructions is not OMIT:
            field_dict["instructions"] = instructions
        if presets is not OMIT:
            field_dict["presets"] = presets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agent_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id", OMIT))

        auto_reopen = d.pop("auto_reopen", OMIT)

        _cadence_seconds = d.pop("cadence_seconds", OMIT)
        cadence_seconds: Cadence | Omit
        if isinstance(_cadence_seconds, Omit):
            cadence_seconds = OMIT
        else:
            cadence_seconds = Cadence(_cadence_seconds)

        enabled = d.pop("enabled", OMIT)

        instructions = d.pop("instructions", OMIT)

        _presets = d.pop("presets", OMIT)
        presets: list[Preset] | Omit = OMIT
        if _presets is not OMIT:
            presets = []
            for presets_item_data in _presets:
                presets_item = Preset(presets_item_data)

                presets.append(presets_item)

        automation_policy = cls(
            agent_id=agent_id,
            auto_reopen=auto_reopen,
            cadence_seconds=cadence_seconds,
            enabled=enabled,
            instructions=instructions,
            presets=presets,
        )

        return automation_policy
