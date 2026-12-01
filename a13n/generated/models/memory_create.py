from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_guidance import FileMemoryGuidance
    from ..models.memory_create_labels import MemoryCreateLabels


T = TypeVar("T", bound="MemoryCreate")


@_attrs_define(repr=False)
class MemoryCreate:
    """`postgres` makes a file memory the Service stores; a Memory Provider's type makes a record memory in that
    provider's backend, under a new namespace or the existing one `namespace` adopts.

        Attributes:
            name (str):
            always_load (list[str] | Omit):
            description (None | str | Omit):
            guidance (FileMemoryGuidance | None | Omit):
            guide (None | str | Omit):
            labels (MemoryCreateLabels | Omit):
            namespace (None | str | Omit):
            provider_id (None | str | Omit):
            type_ (str | Omit):
    """

    name: str
    always_load: list[str] | Omit = OMIT
    description: str | Omit | None = OMIT
    guidance: FileMemoryGuidance | Omit | None = OMIT
    guide: str | Omit | None = OMIT
    labels: MemoryCreateLabels | Omit = OMIT
    namespace: str | Omit | None = OMIT
    provider_id: str | Omit | None = OMIT
    type_: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_memory_guidance import FileMemoryGuidance

        name = self.name

        always_load: list[str] | Omit = OMIT
        if not isinstance(self.always_load, Omit):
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

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        namespace: str | Omit | None
        if isinstance(self.namespace, Omit):
            namespace = OMIT
        else:
            namespace = self.namespace

        provider_id: str | Omit | None
        if isinstance(self.provider_id, Omit):
            provider_id = OMIT
        else:
            provider_id = self.provider_id

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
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
        if namespace is not OMIT:
            field_dict["namespace"] = namespace
        if provider_id is not OMIT:
            field_dict["provider_id"] = provider_id
        if type_ is not OMIT:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_memory_guidance import FileMemoryGuidance
        from ..models.memory_create_labels import MemoryCreateLabels

        d = dict(src_dict)
        name = d.pop("name")

        always_load = cast(list[str], d.pop("always_load", OMIT))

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

        _labels = d.pop("labels", OMIT)
        labels: MemoryCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = MemoryCreateLabels.from_dict(_labels)

        def _parse_namespace(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        namespace = _parse_namespace(d.pop("namespace", OMIT))

        def _parse_provider_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        provider_id = _parse_provider_id(d.pop("provider_id", OMIT))

        type_ = d.pop("type", OMIT)

        memory_create = cls(
            name=name,
            always_load=always_load,
            description=description,
            guidance=guidance,
            guide=guide,
            labels=labels,
            namespace=namespace,
            provider_id=provider_id,
            type_=type_,
        )

        return memory_create
