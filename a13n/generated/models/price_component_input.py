from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.price_tier_input import PriceTierInput


T = TypeVar("T", bound="PriceComponentInput")


@_attrs_define(repr=False)
class PriceComponentInput:
    """One genai-prices usage dimension and its USD unit price.

    Attributes:
        price (float | str):
        price_key (str):
        tiers (list[PriceTierInput] | Omit):
    """

    price: float | str
    price_key: str
    tiers: list[PriceTierInput] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        price: float | str
        price = self.price

        price_key = self.price_key

        tiers: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.tiers, Omit):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "price": price,
                "price_key": price_key,
            }
        )
        if tiers is not OMIT:
            field_dict["tiers"] = tiers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price_tier_input import PriceTierInput

        d = dict(src_dict)

        def _parse_price(data: object) -> float | str:
            from a13n._union import choose_union

            branch = choose_union(data, "a3deab72bdbc")
            if branch == 0:
                return cast(float, data)
            if branch == 1:
                return cast(str, data)
            raise ValueError("Value does not match its Service union branch")

        price = _parse_price(d.pop("price"))

        price_key = d.pop("price_key")

        _tiers = d.pop("tiers", OMIT)
        tiers: list[PriceTierInput] | Omit = OMIT
        if _tiers is not OMIT:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PriceTierInput.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        price_component_input = cls(
            price=price,
            price_key=price_key,
            tiers=tiers,
        )

        return price_component_input
