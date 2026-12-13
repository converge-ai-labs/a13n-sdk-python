from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.organization_request_output import OrganizationRequestOutput
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_target import FileMemoryTarget
    from ..models.organization_history import OrganizationHistory
    from ..models.space_target import SpaceTarget


T = TypeVar("T", bound="OrganizationRequest")


@_attrs_define(repr=False)
class OrganizationRequest:
    """
    Attributes:
        model (str):
        target (FileMemoryTarget | SpaceTarget):
        history (None | OrganizationHistory | Omit):
        instructions (str | Omit):
        output (OrganizationRequestOutput | Omit):
    """

    model: str
    target: FileMemoryTarget | SpaceTarget
    history: OrganizationHistory | Omit | None = OMIT
    instructions: str | Omit = OMIT
    output: OrganizationRequestOutput | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_memory_target import FileMemoryTarget
        from ..models.organization_history import OrganizationHistory

        model = self.model

        target: dict[str, Any]
        if isinstance(self.target, FileMemoryTarget):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        history: dict[str, Any] | Omit | None
        if isinstance(self.history, Omit):
            history = OMIT
        elif isinstance(self.history, OrganizationHistory):
            history = self.history.to_dict()
        else:
            history = self.history

        instructions = self.instructions

        output: str | Omit = OMIT
        if not isinstance(self.output, Omit):
            output = self.output.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
                "target": target,
            }
        )
        if history is not OMIT:
            field_dict["history"] = history
        if instructions is not OMIT:
            field_dict["instructions"] = instructions
        if output is not OMIT:
            field_dict["output"] = output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_memory_target import FileMemoryTarget
        from ..models.organization_history import OrganizationHistory
        from ..models.space_target import SpaceTarget

        d = dict(src_dict)
        model = d.pop("model")

        def _parse_target(data: object) -> FileMemoryTarget | SpaceTarget:
            from a13n._union import choose_union

            branch = choose_union(data, "c3f03d3fcc62")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_organization_target_type_0 = FileMemoryTarget.from_dict(data)

                return componentsschemas_organization_target_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_organization_target_type_1 = SpaceTarget.from_dict(data)

                return componentsschemas_organization_target_type_1
            raise ValueError("Value does not match its Service union branch")

        target = _parse_target(d.pop("target"))

        def _parse_history(data: object) -> OrganizationHistory | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            history_type_0 = OrganizationHistory.from_dict(data)

            return history_type_0

        history = _parse_history(d.pop("history", OMIT))

        instructions = d.pop("instructions", OMIT)

        _output = d.pop("output", OMIT)
        output: OrganizationRequestOutput | Omit
        if isinstance(_output, Omit):
            output = OMIT
        else:
            output = OrganizationRequestOutput(_output)

        organization_request = cls(
            model=model,
            target=target,
            history=history,
            instructions=instructions,
            output=output,
        )

        return organization_request
