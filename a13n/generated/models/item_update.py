from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.item_append import ItemAppend
    from ..models.item_fields import ItemFields
    from ..models.item_update_set import ItemUpdateSet


T = TypeVar("T", bound="ItemUpdate")


@_attrs_define(repr=False)
class ItemUpdate:
    """
    Attributes:
        id (str):
        append (list[ItemAppend] | Omit):
        fields (ItemFields | Omit):
        op (Literal['update'] | Omit):
        set_ (ItemUpdateSet | Omit):
        unset (list[str] | Omit):
    """

    id: str
    append: list[ItemAppend] | Omit = OMIT
    fields: ItemFields | Omit = OMIT
    op: Literal["update"] | Omit = OMIT
    set_: ItemUpdateSet | Omit = OMIT
    unset: list[str] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        append: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.append, Omit):
            append = []
            for append_item_data in self.append:
                append_item = append_item_data.to_dict()
                append.append(append_item)

        fields: dict[str, Any] | Omit = OMIT
        if not isinstance(self.fields, Omit):
            fields = self.fields.to_dict()

        op = self.op

        set_: dict[str, Any] | Omit = OMIT
        if not isinstance(self.set_, Omit):
            set_ = self.set_.to_dict()

        unset: list[str] | Omit = OMIT
        if not isinstance(self.unset, Omit):
            unset = self.unset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if append is not OMIT:
            field_dict["append"] = append
        if fields is not OMIT:
            field_dict["fields"] = fields
        if op is not OMIT:
            field_dict["op"] = op
        if set_ is not OMIT:
            field_dict["set"] = set_
        if unset is not OMIT:
            field_dict["unset"] = unset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.item_append import ItemAppend
        from ..models.item_fields import ItemFields
        from ..models.item_update_set import ItemUpdateSet

        d = dict(src_dict)
        id = d.pop("id")

        _append = d.pop("append", OMIT)
        append: list[ItemAppend] | Omit = OMIT
        if _append is not OMIT:
            append = []
            for append_item_data in _append:
                append_item = ItemAppend.from_dict(append_item_data)

                append.append(append_item)

        _fields = d.pop("fields", OMIT)
        fields: ItemFields | Omit
        if isinstance(_fields, Omit):
            fields = OMIT
        else:
            fields = ItemFields.from_dict(_fields)

        op = d.pop("op", OMIT)
        if not isinstance(op, Omit) and (op != "update" or type(op) is not str):
            raise ValueError("op does not match its Service const")
        op = cast(Literal["update"] | Omit, op)

        _set_ = d.pop("set", OMIT)
        set_: ItemUpdateSet | Omit
        if isinstance(_set_, Omit):
            set_ = OMIT
        else:
            set_ = ItemUpdateSet.from_dict(_set_)

        unset = cast(list[str], d.pop("unset", OMIT))

        item_update = cls(
            id=id,
            append=append,
            fields=fields,
            op=op,
            set_=set_,
            unset=unset,
        )

        item_update.additional_properties = d
        return item_update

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
