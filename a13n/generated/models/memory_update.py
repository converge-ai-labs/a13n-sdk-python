from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_guidance import FileMemoryGuidance
    from ..models.memory_update_labels_type_0 import MemoryUpdateLabelsType0


T = TypeVar("T", bound="MemoryUpdate")


@_attrs_define(repr=False)
class MemoryUpdate:
    """Fields left out stay unchanged; `description: null` clears it and `guide: null` inherits the default.

    Attributes:
        always_load (list[str] | None | Omit):
        description (None | str | Omit):
        guidance (FileMemoryGuidance | None | Omit):
        guide (None | str | Omit):
        labels (MemoryUpdateLabelsType0 | None | Omit):
        name (None | str | Omit):
    """

    always_load: list[str] | Omit | None = OMIT
    description: str | Omit | None = OMIT
    guidance: FileMemoryGuidance | Omit | None = OMIT
    guide: str | Omit | None = OMIT
    labels: MemoryUpdateLabelsType0 | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_memory_guidance import FileMemoryGuidance
        from ..models.memory_update_labels_type_0 import MemoryUpdateLabelsType0

        always_load: list[str] | Omit | None
        if isinstance(self.always_load, Omit):
            always_load = OMIT
        elif isinstance(self.always_load, list):
            always_load = self.always_load

        else:
            always_load = self.always_load

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        guidance: dict[str, Any] | Omit | None
        if isinstance(self.guidance, Omit):
            guidance = OMIT
        elif isinstance(self.guidance, FileMemoryGuidance):
            guidance = self.guidance.to_dict()
        else:
            guidance = self.guidance

        guide: str | Omit | None
        if isinstance(self.guide, Omit):
            guide = OMIT
        else:
            guide = self.guide

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, MemoryUpdateLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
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
        from ..models.memory_update_labels_type_0 import MemoryUpdateLabelsType0

        d = dict(src_dict)

        def _parse_always_load(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                always_load_type_0 = cast(list[str], data)

                return always_load_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        always_load = _parse_always_load(d.pop("always_load", OMIT))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        def _parse_guidance(data: object) -> FileMemoryGuidance | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                guidance_type_0 = FileMemoryGuidance.from_dict(data)

                return guidance_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FileMemoryGuidance | Omit | None, data)

        guidance = _parse_guidance(d.pop("guidance", OMIT))

        def _parse_guide(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        guide = _parse_guide(d.pop("guide", OMIT))

        def _parse_labels(data: object) -> MemoryUpdateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = MemoryUpdateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MemoryUpdateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        memory_update = cls(
            always_load=always_load,
            description=description,
            guidance=guidance,
            guide=guide,
            labels=labels,
            name=name,
        )

        return memory_update
