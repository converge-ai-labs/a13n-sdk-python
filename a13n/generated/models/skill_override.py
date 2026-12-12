from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.skill_trigger_override import SkillTriggerOverride


T = TypeVar("T", bound="SkillOverride")


@_attrs_define(repr=False)
class SkillOverride:
    """
    Attributes:
        expose_in_instructions (bool | None | Omit):
        trigger_override (None | SkillTriggerOverride | Omit):
    """

    expose_in_instructions: bool | Omit | None = OMIT
    trigger_override: SkillTriggerOverride | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.skill_trigger_override import SkillTriggerOverride

        expose_in_instructions: bool | Omit | None
        if isinstance(self.expose_in_instructions, Omit):
            expose_in_instructions = OMIT
        else:
            expose_in_instructions = self.expose_in_instructions

        trigger_override: dict[str, Any] | Omit | None
        if isinstance(self.trigger_override, Omit):
            trigger_override = OMIT
        elif isinstance(self.trigger_override, SkillTriggerOverride):
            trigger_override = self.trigger_override.to_dict()
        else:
            trigger_override = self.trigger_override

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if expose_in_instructions is not OMIT:
            field_dict["expose_in_instructions"] = expose_in_instructions
        if trigger_override is not OMIT:
            field_dict["trigger_override"] = trigger_override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_trigger_override import SkillTriggerOverride

        d = dict(src_dict)

        def _parse_expose_in_instructions(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        expose_in_instructions = _parse_expose_in_instructions(d.pop("expose_in_instructions", OMIT))

        def _parse_trigger_override(data: object) -> SkillTriggerOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_override_type_0 = SkillTriggerOverride.from_dict(data)

                return trigger_override_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SkillTriggerOverride | Omit | None, data)

        trigger_override = _parse_trigger_override(d.pop("trigger_override", OMIT))

        skill_override = cls(
            expose_in_instructions=expose_in_instructions,
            trigger_override=trigger_override,
        )

        return skill_override
