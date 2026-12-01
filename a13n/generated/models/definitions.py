from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.definition import Definition
    from ..models.definition_reference import DefinitionReference


T = TypeVar("T", bound="Definitions")


@_attrs_define(repr=False)
class Definitions:
    """
    Attributes:
        items (list[Definition] | Omit):
        missing (list[str] | Omit):
        oversized (list[DefinitionReference] | Omit):
    """

    items: list[Definition] | Omit = OMIT
    missing: list[str] | Omit = OMIT
    oversized: list[DefinitionReference] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.items, Omit):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        missing: list[str] | Omit = OMIT
        if not isinstance(self.missing, Omit):
            missing = self.missing

        oversized: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.oversized, Omit):
            oversized = []
            for oversized_item_data in self.oversized:
                oversized_item = oversized_item_data.to_dict()
                oversized.append(oversized_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not OMIT:
            field_dict["items"] = items
        if missing is not OMIT:
            field_dict["missing"] = missing
        if oversized is not OMIT:
            field_dict["oversized"] = oversized

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.definition import Definition
        from ..models.definition_reference import DefinitionReference

        d = dict(src_dict)
        _items = d.pop("items", OMIT)
        items: list[Definition] | Omit = OMIT
        if _items is not OMIT:
            items = []
            for items_item_data in _items:
                items_item = Definition.from_dict(items_item_data)

                items.append(items_item)

        missing = cast(list[str], d.pop("missing", OMIT))

        _oversized = d.pop("oversized", OMIT)
        oversized: list[DefinitionReference] | Omit = OMIT
        if _oversized is not OMIT:
            oversized = []
            for oversized_item_data in _oversized:
                oversized_item = DefinitionReference.from_dict(oversized_item_data)

                oversized.append(oversized_item)

        definitions = cls(
            items=items,
            missing=missing,
            oversized=oversized,
        )

        definitions.additional_properties = d
        return definitions

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
