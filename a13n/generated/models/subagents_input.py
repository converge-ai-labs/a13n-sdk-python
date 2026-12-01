from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.subagents_input_mode import SubagentsInputMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.dynamic_subagents_input import DynamicSubagentsInput
    from ..models.subagents_input_named import SubagentsInputNamed


T = TypeVar("T", bound="SubagentsInput")


@_attrs_define(repr=False)
class SubagentsInput:
    """
    Attributes:
        dynamic (DynamicSubagentsInput | Omit): Root-only task-specific delegation within the parent's capability
            boundary.
        mode (SubagentsInputMode | Omit):
        named (SubagentsInputNamed | Omit):
    """

    dynamic: DynamicSubagentsInput | Omit = OMIT
    mode: SubagentsInputMode | Omit = OMIT
    named: SubagentsInputNamed | Omit = OMIT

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
        from ..models.dynamic_subagents_input import DynamicSubagentsInput
        from ..models.subagents_input_named import SubagentsInputNamed

        d = dict(src_dict)
        _dynamic = d.pop("dynamic", OMIT)
        dynamic: DynamicSubagentsInput | Omit
        if isinstance(_dynamic, Omit):
            dynamic = OMIT
        else:
            dynamic = DynamicSubagentsInput.from_dict(_dynamic)

        _mode = d.pop("mode", OMIT)
        mode: SubagentsInputMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = SubagentsInputMode(_mode)

        _named = d.pop("named", OMIT)
        named: SubagentsInputNamed | Omit
        if isinstance(_named, Omit):
            named = OMIT
        else:
            named = SubagentsInputNamed.from_dict(_named)

        subagents_input = cls(
            dynamic=dynamic,
            mode=mode,
            named=named,
        )

        return subagents_input
