from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.skill_trigger_override import SkillTriggerOverride


T = TypeVar("T", bound="SkillSelection")


@_attrs_define(repr=False)
class SkillSelection:
    """
    Attributes:
        skill_id (str):
        expose_in_instructions (bool | None | Omit):
        revision_id (None | str | Omit):
        trigger_override (None | SkillTriggerOverride | Omit):
    """

    skill_id: str
    expose_in_instructions: bool | Omit | None = OMIT
    revision_id: str | Omit | None = OMIT
    trigger_override: SkillTriggerOverride | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.skill_trigger_override import SkillTriggerOverride

        skill_id = self.skill_id

        expose_in_instructions: bool | Omit | None
        if isinstance(self.expose_in_instructions, Omit):
            expose_in_instructions = OMIT
        else:
            expose_in_instructions = self.expose_in_instructions

        revision_id: str | Omit | None
        if isinstance(self.revision_id, Omit):
            revision_id = OMIT
        else:
            revision_id = self.revision_id

        trigger_override: dict[str, Any] | Omit | None
        if isinstance(self.trigger_override, Omit):
            trigger_override = OMIT
        elif isinstance(self.trigger_override, SkillTriggerOverride):
            trigger_override = self.trigger_override.to_dict()
        else:
            trigger_override = self.trigger_override

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "skill_id": skill_id,
            }
        )
        if expose_in_instructions is not OMIT:
            field_dict["expose_in_instructions"] = expose_in_instructions
        if revision_id is not OMIT:
            field_dict["revision_id"] = revision_id
        if trigger_override is not OMIT:
            field_dict["trigger_override"] = trigger_override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_trigger_override import SkillTriggerOverride

        d = dict(src_dict)
        skill_id = d.pop("skill_id")

        def _parse_expose_in_instructions(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        expose_in_instructions = _parse_expose_in_instructions(d.pop("expose_in_instructions", OMIT))

        def _parse_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        revision_id = _parse_revision_id(d.pop("revision_id", OMIT))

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

        skill_selection = cls(
            skill_id=skill_id,
            expose_in_instructions=expose_in_instructions,
            revision_id=revision_id,
            trigger_override=trigger_override,
        )

        return skill_selection
