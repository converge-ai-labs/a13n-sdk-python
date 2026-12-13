from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UrlPart")


@_attrs_define(repr=False)
class UrlPart:
    """
    Attributes:
        type_ (Literal['url']):
        url (str):
    """

    type_: Literal["url"] = _attrs_field(default="url", kw_only=True)
    url: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")
        if type_ != "url" or type(type_) is not str:
            raise ValueError("type does not match its Service const")
        type_ = cast(Literal["url"], type_)

        url = d.pop("url")

        url_part = cls(
            type_=type_,
            url=url,
        )

        return url_part
