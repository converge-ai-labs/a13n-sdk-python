from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AssetPart")


@_attrs_define(repr=False)
class AssetPart:
    """
    Attributes:
        asset_id (str):
        type_ (Literal['asset']):
    """

    asset_id: str
    type_: Literal["asset"] = _attrs_field(default="asset", kw_only=True)

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "asset_id": asset_id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("asset_id")

        type_ = d.pop("type")
        if type_ != "asset" or type(type_) is not str:
            raise ValueError("type does not match its Service const")
        type_ = cast(Literal["asset"], type_)

        asset_part = cls(
            asset_id=asset_id,
            type_=type_,
        )

        return asset_part
