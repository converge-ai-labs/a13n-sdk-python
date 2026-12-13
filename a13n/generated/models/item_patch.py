from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.item_creation import ItemCreation
    from ..models.item_update import ItemUpdate


T = TypeVar("T", bound="ItemPatch")


@_attrs_define(repr=False)
class ItemPatch:
    """The ordered display changes produced by one event.

    Attributes:
        changes (list[ItemCreation | ItemUpdate]):
    """

    changes: list[ItemCreation | ItemUpdate]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.item_creation import ItemCreation

        changes = []
        for changes_item_data in self.changes:
            changes_item: dict[str, Any]
            if isinstance(changes_item_data, ItemCreation):
                changes_item = changes_item_data.to_dict()
            else:
                changes_item = changes_item_data.to_dict()

            changes.append(changes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changes": changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.item_creation import ItemCreation
        from ..models.item_update import ItemUpdate

        d = dict(src_dict)
        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:

            def _parse_changes_item(data: object) -> ItemCreation | ItemUpdate:
                from a13n._union import choose_union

                branch = choose_union(data, "2d5e3fa41071")
                if branch == 0:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_item_change_type_0 = ItemCreation.from_dict(data)

                    return componentsschemas_item_change_type_0
                if branch == 1:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_item_change_type_1 = ItemUpdate.from_dict(data)

                    return componentsschemas_item_change_type_1
                raise ValueError("Value does not match its Service union branch")

            changes_item = _parse_changes_item(changes_item_data)

            changes.append(changes_item)

        item_patch = cls(
            changes=changes,
        )

        item_patch.additional_properties = d
        return item_patch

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
