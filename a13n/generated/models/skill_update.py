from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.skill_update_labels import SkillUpdateLabels


T = TypeVar("T", bound="SkillUpdate")


@_attrs_define(repr=False)
class SkillUpdate:
    """
    Attributes:
        description (None | str | Omit):
        labels (SkillUpdateLabels | Omit):
        name (str | Omit):
    """

    description: str | Omit | None = OMIT
    labels: SkillUpdateLabels | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_update_labels import SkillUpdateLabels

        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: SkillUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = SkillUpdateLabels.from_dict(_labels)

        name = d.pop("name", OMIT)

        skill_update = cls(
            description=description,
            labels=labels,
            name=name,
        )

        return skill_update
