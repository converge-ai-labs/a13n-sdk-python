from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="StoreOnly")


@_attrs_define(repr=False)
class StoreOnly:
    """
    Attributes:
        mode (Literal['store_only'] | Omit):
    """

    mode: Literal["store_only"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mode is not OMIT:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "store_only" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["store_only"] | Omit, mode)

        store_only = cls(
            mode=mode,
        )

        return store_only
