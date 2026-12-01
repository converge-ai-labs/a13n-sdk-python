from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_guidance import FileMemoryGuidance
    from ..models.memory_space_update_labels_type_0 import MemorySpaceUpdateLabelsType0
    from ..models.organization_policy import OrganizationPolicy


T = TypeVar("T", bound="MemorySpaceUpdate")


@_attrs_define(repr=False)
class MemorySpaceUpdate:
    """
    Attributes:
        always_load (list[str] | None | Omit):
        description (None | str | Omit):
        enabled (bool | None | Omit):
        guidance (FileMemoryGuidance | None | Omit):
        labels (MemorySpaceUpdateLabelsType0 | None | Omit):
        name (None | str | Omit):
        organization (None | OrganizationPolicy | Omit):
    """

    always_load: list[str] | Omit | None = OMIT
    description: str | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    guidance: FileMemoryGuidance | Omit | None = OMIT
    labels: MemorySpaceUpdateLabelsType0 | Omit | None = OMIT
    name: str | Omit | None = OMIT
    organization: OrganizationPolicy | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_memory_guidance import FileMemoryGuidance
        from ..models.memory_space_update_labels_type_0 import MemorySpaceUpdateLabelsType0
        from ..models.organization_policy import OrganizationPolicy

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

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        guidance: dict[str, Any] | Omit | None
        if isinstance(self.guidance, Omit):
            guidance = OMIT
        elif isinstance(self.guidance, FileMemoryGuidance):
            guidance = self.guidance.to_dict()
        else:
            guidance = self.guidance

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, MemorySpaceUpdateLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        organization: dict[str, Any] | Omit | None
        if isinstance(self.organization, Omit):
            organization = OMIT
        elif isinstance(self.organization, OrganizationPolicy):
            organization = self.organization.to_dict()
        else:
            organization = self.organization

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if always_load is not OMIT:
            field_dict["always_load"] = always_load
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if guidance is not OMIT:
            field_dict["guidance"] = guidance
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name
        if organization is not OMIT:
            field_dict["organization"] = organization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_memory_guidance import FileMemoryGuidance
        from ..models.memory_space_update_labels_type_0 import MemorySpaceUpdateLabelsType0
        from ..models.organization_policy import OrganizationPolicy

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

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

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

        def _parse_labels(data: object) -> MemorySpaceUpdateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = MemorySpaceUpdateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MemorySpaceUpdateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_organization(data: object) -> OrganizationPolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                organization_type_0 = OrganizationPolicy.from_dict(data)

                return organization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(OrganizationPolicy | Omit | None, data)

        organization = _parse_organization(d.pop("organization", OMIT))

        memory_space_update = cls(
            always_load=always_load,
            description=description,
            enabled=enabled,
            guidance=guidance,
            labels=labels,
            name=name,
            organization=organization,
        )

        return memory_space_update
