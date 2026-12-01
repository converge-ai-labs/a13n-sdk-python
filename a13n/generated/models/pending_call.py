from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.pending_call_arguments import PendingCallArguments
    from ..models.pending_call_presentation_type_0 import PendingCallPresentationType0


T = TypeVar("T", bound="PendingCall")


@_attrs_define(repr=False)
class PendingCall:
    """
    Attributes:
        arguments (PendingCallArguments):
        tool_call_id (str):
        tool_name (str):
        presentation (None | PendingCallPresentationType0 | Omit):
        terminal (bool | Omit):
    """

    arguments: PendingCallArguments
    tool_call_id: str
    tool_name: str
    presentation: PendingCallPresentationType0 | Omit | None = OMIT
    terminal: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.pending_call_presentation_type_0 import PendingCallPresentationType0

        arguments = self.arguments.to_dict()

        tool_call_id = self.tool_call_id

        tool_name = self.tool_name

        presentation: dict[str, Any] | Omit | None
        if isinstance(self.presentation, Omit):
            presentation = OMIT
        elif isinstance(self.presentation, PendingCallPresentationType0):
            presentation = self.presentation.to_dict()
        else:
            presentation = self.presentation

        terminal = self.terminal

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "arguments": arguments,
                "tool_call_id": tool_call_id,
                "tool_name": tool_name,
            }
        )
        if presentation is not OMIT:
            field_dict["presentation"] = presentation
        if terminal is not OMIT:
            field_dict["terminal"] = terminal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pending_call_arguments import PendingCallArguments
        from ..models.pending_call_presentation_type_0 import PendingCallPresentationType0

        d = dict(src_dict)
        arguments = PendingCallArguments.from_dict(d.pop("arguments"))

        tool_call_id = d.pop("tool_call_id")

        tool_name = d.pop("tool_name")

        def _parse_presentation(data: object) -> PendingCallPresentationType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                presentation_type_0 = PendingCallPresentationType0.from_dict(data)

                return presentation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(PendingCallPresentationType0 | Omit | None, data)

        presentation = _parse_presentation(d.pop("presentation", OMIT))

        terminal = d.pop("terminal", OMIT)

        pending_call = cls(
            arguments=arguments,
            tool_call_id=tool_call_id,
            tool_name=tool_name,
            presentation=presentation,
            terminal=terminal,
        )

        return pending_call
