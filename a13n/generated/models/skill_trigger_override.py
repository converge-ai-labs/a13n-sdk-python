from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.skill_trigger_override_mode import SkillTriggerOverrideMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_path_trigger import FilePathTrigger
    from ..models.shell_command_trigger import ShellCommandTrigger
    from ..models.tool_group_trigger import ToolGroupTrigger
    from ..models.tool_trigger import ToolTrigger


T = TypeVar("T", bound="SkillTriggerOverride")


@_attrs_define(repr=False)
class SkillTriggerOverride:
    """Inherit, clear, replace, or append to a skill's declared triggers.

    Attributes:
        mode (SkillTriggerOverrideMode | Omit):
        rules (list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit):
    """

    mode: SkillTriggerOverrideMode | Omit = OMIT
    rules: list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_path_trigger import FilePathTrigger
        from ..models.shell_command_trigger import ShellCommandTrigger
        from ..models.tool_trigger import ToolTrigger

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        rules: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.rules, Omit):
            rules = []
            for rules_item_data in self.rules:
                rules_item: dict[str, Any]
                if isinstance(rules_item_data, ShellCommandTrigger):
                    rules_item = rules_item_data.to_dict()
                elif isinstance(rules_item_data, FilePathTrigger):
                    rules_item = rules_item_data.to_dict()
                elif isinstance(rules_item_data, ToolTrigger):
                    rules_item = rules_item_data.to_dict()
                else:
                    rules_item = rules_item_data.to_dict()

                rules.append(rules_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mode is not OMIT:
            field_dict["mode"] = mode
        if rules is not OMIT:
            field_dict["rules"] = rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_path_trigger import FilePathTrigger
        from ..models.shell_command_trigger import ShellCommandTrigger
        from ..models.tool_group_trigger import ToolGroupTrigger
        from ..models.tool_trigger import ToolTrigger

        d = dict(src_dict)
        _mode = d.pop("mode", OMIT)
        mode: SkillTriggerOverrideMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = SkillTriggerOverrideMode(_mode)

        _rules = d.pop("rules", OMIT)
        rules: list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit = OMIT
        if _rules is not OMIT:
            rules = []
            for rules_item_data in _rules:

                def _parse_rules_item(
                    data: object,
                ) -> FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger:
                    from a13n._union import choose_union

                    branch = choose_union(data, "3b123e1fac74")
                    if branch == 0:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_0 = ShellCommandTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_0
                    if branch == 1:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_1 = FilePathTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_1
                    if branch == 2:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_2 = ToolTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_2
                    if branch == 3:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_3 = ToolGroupTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_3
                    raise ValueError("Value does not match its Service union branch")

                rules_item = _parse_rules_item(rules_item_data)

                rules.append(rules_item)

        skill_trigger_override = cls(
            mode=mode,
            rules=rules,
        )

        return skill_trigger_override
