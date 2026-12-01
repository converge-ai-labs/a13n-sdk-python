from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.skill_duplicate_labels_type_0 import SkillDuplicateLabelsType0


T = TypeVar("T", bound="SkillDuplicate")


@_attrs_define(repr=False)
class SkillDuplicate:
    """
    Attributes:
        description (None | str | Omit):
        labels (None | SkillDuplicateLabelsType0 | Omit):
        name (None | str | Omit):
        revision_id (None | str | Omit):
    """

    description: str | Omit | None = OMIT
    labels: SkillDuplicateLabelsType0 | Omit | None = OMIT
    name: str | Omit | None = OMIT
    revision_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.skill_duplicate_labels_type_0 import SkillDuplicateLabelsType0

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, SkillDuplicateLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        revision_id: str | Omit | None
        if isinstance(self.revision_id, Omit):
            revision_id = OMIT
        else:
            revision_id = self.revision_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name
        if revision_id is not OMIT:
            field_dict["revision_id"] = revision_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_duplicate_labels_type_0 import SkillDuplicateLabelsType0

        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        def _parse_labels(data: object) -> SkillDuplicateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = SkillDuplicateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SkillDuplicateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        revision_id = _parse_revision_id(d.pop("revision_id", OMIT))

        skill_duplicate = cls(
            description=description,
            labels=labels,
            name=name,
            revision_id=revision_id,
        )

        return skill_duplicate
