from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.item import Item


T = TypeVar("T", bound="ItemCreation")


@_attrs_define(repr=False)
class ItemCreation:
    """
    Attributes:
        item (Item):
        op (Literal['create'] | Omit):
    """

    item: Item
    op: Literal["create"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item = self.item.to_dict()

        op = self.op

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item": item,
            }
        )
        if op is not OMIT:
            field_dict["op"] = op

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.item import Item

        d = dict(src_dict)
        item = Item.from_dict(d.pop("item"))

        op = d.pop("op", OMIT)
        if not isinstance(op, Omit) and (op != "create" or type(op) is not str):
            raise ValueError("op does not match its Service const")
        op = cast(Literal["create"] | Omit, op)

        item_creation = cls(
            item=item,
            op=op,
        )

        item_creation.additional_properties = d
        return item_creation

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
