from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.template_duplicate_labels_type_0 import TemplateDuplicateLabelsType0


T = TypeVar("T", bound="TemplateDuplicate")


@_attrs_define(repr=False)
class TemplateDuplicate:
    """
    Attributes:
        description (None | str | Omit):
        labels (None | TemplateDuplicateLabelsType0 | Omit):
        name (None | str | Omit):
    """

    description: str | Omit | None = OMIT
    labels: TemplateDuplicateLabelsType0 | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.template_duplicate_labels_type_0 import TemplateDuplicateLabelsType0

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, TemplateDuplicateLabelsType0):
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
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.template_duplicate_labels_type_0 import TemplateDuplicateLabelsType0

        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        def _parse_labels(data: object) -> TemplateDuplicateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = TemplateDuplicateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(TemplateDuplicateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        template_duplicate = cls(
            description=description,
            labels=labels,
            name=name,
        )

        return template_duplicate
