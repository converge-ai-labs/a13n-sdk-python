from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_guidance import FileMemoryGuidance
    from ..models.memory_update_labels import MemoryUpdateLabels


T = TypeVar("T", bound="MemoryUpdate")


@_attrs_define(repr=False)
class MemoryUpdate:
    """Fields left out stay unchanged; `description: null` clears it and `guide: null` inherits the default.

    Attributes:
        always_load (list[str] | Omit):
        description (None | str | Omit):
        guidance (FileMemoryGuidance | Omit):
        guide (None | str | Omit):
        labels (MemoryUpdateLabels | Omit):
        name (str | Omit):
    """

    always_load: list[str] | Omit = OMIT
    description: str | Omit | None = OMIT
    guidance: FileMemoryGuidance | Omit = OMIT
    guide: str | Omit | None = OMIT
    labels: MemoryUpdateLabels | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        always_load: list[str] | Omit = OMIT
        if not isinstance(self.always_load, Omit):
            always_load = self.always_load

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        guidance: dict[str, Any] | Omit = OMIT
        if not isinstance(self.guidance, Omit):
            guidance = self.guidance.to_dict()

        guide: str | Omit | None
        if isinstance(self.guide, Omit):
            guide = OMIT
        else:
            guide = self.guide

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if always_load is not OMIT:
            field_dict["always_load"] = always_load
        if description is not OMIT:
            field_dict["description"] = description
        if guidance is not OMIT:
            field_dict["guidance"] = guidance
        if guide is not OMIT:
            field_dict["guide"] = guide
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_memory_guidance import FileMemoryGuidance
        from ..models.memory_update_labels import MemoryUpdateLabels

        d = dict(src_dict)
        always_load = cast(list[str], d.pop("always_load", OMIT))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _guidance = d.pop("guidance", OMIT)
        guidance: FileMemoryGuidance | Omit
        if isinstance(_guidance, Omit):
            guidance = OMIT
        else:
            guidance = FileMemoryGuidance.from_dict(_guidance)

        def _parse_guide(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        guide = _parse_guide(d.pop("guide", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: MemoryUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = MemoryUpdateLabels.from_dict(_labels)

        name = d.pop("name", OMIT)

        memory_update = cls(
            always_load=always_load,
            description=description,
            guidance=guidance,
            guide=guide,
            labels=labels,
            name=name,
        )

        return memory_update
