from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_memory_guidance import FileMemoryGuidance
    from ..models.memory_space_update_labels import MemorySpaceUpdateLabels
    from ..models.organization_policy import OrganizationPolicy


T = TypeVar("T", bound="MemorySpaceUpdate")


@_attrs_define(repr=False)
class MemorySpaceUpdate:
    """
    Attributes:
        always_load (list[str] | Omit):
        description (None | str | Omit):
        enabled (bool | Omit):
        guidance (FileMemoryGuidance | Omit):
        labels (MemorySpaceUpdateLabels | Omit):
        name (str | Omit):
        organization (OrganizationPolicy | Omit):
    """

    always_load: list[str] | Omit = OMIT
    description: str | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    guidance: FileMemoryGuidance | Omit = OMIT
    labels: MemorySpaceUpdateLabels | Omit = OMIT
    name: str | Omit = OMIT
    organization: OrganizationPolicy | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        always_load: list[str] | Omit = OMIT
        if not isinstance(self.always_load, Omit):
            always_load = self.always_load

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        enabled = self.enabled

        guidance: dict[str, Any] | Omit = OMIT
        if not isinstance(self.guidance, Omit):
            guidance = self.guidance.to_dict()

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        name = self.name

        organization: dict[str, Any] | Omit = OMIT
        if not isinstance(self.organization, Omit):
            organization = self.organization.to_dict()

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
        from ..models.memory_space_update_labels import MemorySpaceUpdateLabels
        from ..models.organization_policy import OrganizationPolicy

        d = dict(src_dict)
        always_load = cast(list[str], d.pop("always_load", OMIT))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        enabled = d.pop("enabled", OMIT)

        _guidance = d.pop("guidance", OMIT)
        guidance: FileMemoryGuidance | Omit
        if isinstance(_guidance, Omit):
            guidance = OMIT
        else:
            guidance = FileMemoryGuidance.from_dict(_guidance)

        _labels = d.pop("labels", OMIT)
        labels: MemorySpaceUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = MemorySpaceUpdateLabels.from_dict(_labels)

        name = d.pop("name", OMIT)

        _organization = d.pop("organization", OMIT)
        organization: OrganizationPolicy | Omit
        if isinstance(_organization, Omit):
            organization = OMIT
        else:
            organization = OrganizationPolicy.from_dict(_organization)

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
