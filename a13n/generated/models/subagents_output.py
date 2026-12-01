from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.subagents_output_mode import SubagentsOutputMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.dynamic_subagents_output import DynamicSubagentsOutput
    from ..models.subagents_output_named import SubagentsOutputNamed


T = TypeVar("T", bound="SubagentsOutput")


@_attrs_define(repr=False)
class SubagentsOutput:
    """
    Attributes:
        dynamic (DynamicSubagentsOutput | Omit): Root-only task-specific delegation within the parent's capability
            boundary.
        mode (SubagentsOutputMode | Omit):
        named (SubagentsOutputNamed | Omit):
    """

    dynamic: DynamicSubagentsOutput | Omit = OMIT
    mode: SubagentsOutputMode | Omit = OMIT
    named: SubagentsOutputNamed | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        dynamic: dict[str, Any] | Omit = OMIT
        if not isinstance(self.dynamic, Omit):
            dynamic = self.dynamic.to_dict()

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        named: dict[str, Any] | Omit = OMIT
        if not isinstance(self.named, Omit):
            named = self.named.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dynamic is not OMIT:
            field_dict["dynamic"] = dynamic
        if mode is not OMIT:
            field_dict["mode"] = mode
        if named is not OMIT:
            field_dict["named"] = named

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dynamic_subagents_output import DynamicSubagentsOutput
        from ..models.subagents_output_named import SubagentsOutputNamed

        d = dict(src_dict)
        _dynamic = d.pop("dynamic", OMIT)
        dynamic: DynamicSubagentsOutput | Omit
        if isinstance(_dynamic, Omit):
            dynamic = OMIT
        else:
            dynamic = DynamicSubagentsOutput.from_dict(_dynamic)

        _mode = d.pop("mode", OMIT)
        mode: SubagentsOutputMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = SubagentsOutputMode(_mode)

        _named = d.pop("named", OMIT)
        named: SubagentsOutputNamed | Omit
        if isinstance(_named, Omit):
            named = OMIT
        else:
            named = SubagentsOutputNamed.from_dict(_named)

        subagents_output = cls(
            dynamic=dynamic,
            mode=mode,
            named=named,
        )

        return subagents_output
