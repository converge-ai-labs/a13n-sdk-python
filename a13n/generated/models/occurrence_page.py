from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.occurrence_summary import OccurrenceSummary


T = TypeVar("T", bound="OccurrencePage")


@_attrs_define(repr=False)
class OccurrencePage:
    """
    Attributes:
        items (list[OccurrenceSummary]):
        next_cursor (None | str | Omit):
    """

    items: list[OccurrenceSummary]
    next_cursor: str | Omit | None = OMIT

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
        from ..models.occurrence_summary import OccurrenceSummary

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = OccurrenceSummary.from_dict(items_item_data)

            items.append(items_item)

        def _parse_next_cursor(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", OMIT))

        occurrence_page = cls(
            items=items,
            next_cursor=next_cursor,
        )

        return occurrence_page
