from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.memory_organization import MemoryOrganization


T = TypeVar("T", bound="MemoryOrganizationPage")


@_attrs_define(repr=False)
class MemoryOrganizationPage:
    """
    Attributes:
        items (list[MemoryOrganization]):
        next_cursor (None | str | Omit):
    """

    items: list[MemoryOrganization]
    next_cursor: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        next_cursor: str | Omit | None
        if isinstance(self.next_cursor, Omit):
            next_cursor = OMIT
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
            }
        )
        if next_cursor is not OMIT:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_organization import MemoryOrganization

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = MemoryOrganization.from_dict(items_item_data)

            items.append(items_item)

        def _parse_next_cursor(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", OMIT))

        memory_organization_page = cls(
            items=items,
            next_cursor=next_cursor,
        )

        memory_organization_page.additional_properties = d
        return memory_organization_page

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
