from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.skill_policy_gate_mode import SkillPolicyGateMode
from ..models.skill_policy_instruction_catalog_type_0 import SkillPolicyInstructionCatalogType0
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.skill_policy_builtin_overrides import SkillPolicyBuiltinOverrides


T = TypeVar("T", bound="SkillPolicy")


@_attrs_define(repr=False)
class SkillPolicy:
    """Instruction catalog and review delivery for the Agent's bound skills.

    Attributes:
        builtin_overrides (SkillPolicyBuiltinOverrides | Omit):
        gate_mode (SkillPolicyGateMode | Omit):
        instruction_catalog (None | SkillPolicyInstructionCatalogType0 | Omit):
        max_blocks_per_skill (int | Omit):
        max_inline_bytes (int | Omit):
        max_skills_per_checkpoint (int | Omit):
    """

    builtin_overrides: SkillPolicyBuiltinOverrides | Omit = OMIT
    gate_mode: SkillPolicyGateMode | Omit = OMIT
    instruction_catalog: SkillPolicyInstructionCatalogType0 | Omit | None = OMIT
    max_blocks_per_skill: int | Omit = OMIT
    max_inline_bytes: int | Omit = OMIT
    max_skills_per_checkpoint: int | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        builtin_overrides: dict[str, Any] | Omit = OMIT
        if not isinstance(self.builtin_overrides, Omit):
            builtin_overrides = self.builtin_overrides.to_dict()

        gate_mode: str | Omit = OMIT
        if not isinstance(self.gate_mode, Omit):
            gate_mode = self.gate_mode.value

        instruction_catalog: str | Omit | None
        if isinstance(self.instruction_catalog, Omit):
            instruction_catalog = OMIT
        elif isinstance(self.instruction_catalog, SkillPolicyInstructionCatalogType0):
            instruction_catalog = self.instruction_catalog.value
        else:
            instruction_catalog = self.instruction_catalog

        max_blocks_per_skill = self.max_blocks_per_skill

        max_inline_bytes = self.max_inline_bytes

        max_skills_per_checkpoint = self.max_skills_per_checkpoint

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if builtin_overrides is not OMIT:
            field_dict["builtin_overrides"] = builtin_overrides
        if gate_mode is not OMIT:
            field_dict["gate_mode"] = gate_mode
        if instruction_catalog is not OMIT:
            field_dict["instruction_catalog"] = instruction_catalog
        if max_blocks_per_skill is not OMIT:
            field_dict["max_blocks_per_skill"] = max_blocks_per_skill
        if max_inline_bytes is not OMIT:
            field_dict["max_inline_bytes"] = max_inline_bytes
        if max_skills_per_checkpoint is not OMIT:
            field_dict["max_skills_per_checkpoint"] = max_skills_per_checkpoint

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_policy_builtin_overrides import SkillPolicyBuiltinOverrides

        d = dict(src_dict)
        _builtin_overrides = d.pop("builtin_overrides", OMIT)
        builtin_overrides: SkillPolicyBuiltinOverrides | Omit
        if isinstance(_builtin_overrides, Omit):
            builtin_overrides = OMIT
        else:
            builtin_overrides = SkillPolicyBuiltinOverrides.from_dict(_builtin_overrides)

        _gate_mode = d.pop("gate_mode", OMIT)
        gate_mode: SkillPolicyGateMode | Omit
        if isinstance(_gate_mode, Omit):
            gate_mode = OMIT
        else:
            gate_mode = SkillPolicyGateMode(_gate_mode)

        def _parse_instruction_catalog(data: object) -> SkillPolicyInstructionCatalogType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                instruction_catalog_type_0 = SkillPolicyInstructionCatalogType0(data)

                return instruction_catalog_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SkillPolicyInstructionCatalogType0 | Omit | None, data)

        instruction_catalog = _parse_instruction_catalog(d.pop("instruction_catalog", OMIT))

        max_blocks_per_skill = d.pop("max_blocks_per_skill", OMIT)

        max_inline_bytes = d.pop("max_inline_bytes", OMIT)

        max_skills_per_checkpoint = d.pop("max_skills_per_checkpoint", OMIT)

        skill_policy = cls(
            builtin_overrides=builtin_overrides,
            gate_mode=gate_mode,
            instruction_catalog=instruction_catalog,
            max_blocks_per_skill=max_blocks_per_skill,
            max_inline_bytes=max_inline_bytes,
            max_skills_per_checkpoint=max_skills_per_checkpoint,
        )

        return skill_policy
