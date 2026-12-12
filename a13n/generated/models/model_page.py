from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.model import Model
    from ..models.model_page_pricing_status_by_key_type_0 import ModelPagePricingStatusByKeyType0


T = TypeVar("T", bound="ModelPage")


@_attrs_define(repr=False)
class ModelPage:
    """
    Attributes:
        items (list[Model]):
        next_cursor (None | str):
        pricing_status_by_key (ModelPagePricingStatusByKeyType0 | None | Omit):
    """

    items: list[Model]
    next_cursor: str | None
    pricing_status_by_key: ModelPagePricingStatusByKeyType0 | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_page_pricing_status_by_key_type_0 import ModelPagePricingStatusByKeyType0

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        next_cursor: str | None
        next_cursor = self.next_cursor

        pricing_status_by_key: dict[str, Any] | Omit | None
        if isinstance(self.pricing_status_by_key, Omit):
            pricing_status_by_key = OMIT
        elif isinstance(self.pricing_status_by_key, ModelPagePricingStatusByKeyType0):
            pricing_status_by_key = self.pricing_status_by_key.to_dict()
        else:
            pricing_status_by_key = self.pricing_status_by_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "next_cursor": next_cursor,
            }
        )
        if pricing_status_by_key is not OMIT:
            field_dict["pricing_status_by_key"] = pricing_status_by_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model import Model
        from ..models.model_page_pricing_status_by_key_type_0 import ModelPagePricingStatusByKeyType0

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = Model.from_dict(items_item_data)

            items.append(items_item)

        def _parse_next_cursor(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        def _parse_pricing_status_by_key(data: object) -> ModelPagePricingStatusByKeyType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_status_by_key_type_0 = ModelPagePricingStatusByKeyType0.from_dict(data)

                return pricing_status_by_key_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelPagePricingStatusByKeyType0 | Omit | None, data)

        pricing_status_by_key = _parse_pricing_status_by_key(d.pop("pricing_status_by_key", OMIT))

        model_page = cls(
            items=items,
            next_cursor=next_cursor,
            pricing_status_by_key=pricing_status_by_key,
        )

        model_page.additional_properties = d
        return model_page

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
