from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AllowlistDestinations")


@_attrs_define(repr=False)
class AllowlistDestinations:
    """
    Attributes:
        mode (Literal['allowlist']):
        hosts (list[str] | Omit):
    """

    mode: Literal["allowlist"]
    hosts: list[str] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        hosts: list[str] | Omit = OMIT
        if not isinstance(self.hosts, Omit):
            hosts = self.hosts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
            }
        )
        if hosts is not OMIT:
            field_dict["hosts"] = hosts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = d.pop("mode")
        if mode != "allowlist" or type(mode) is not str:
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["allowlist"], mode)

        hosts = cast(list[str], d.pop("hosts", OMIT))

        allowlist_destinations = cls(
            mode=mode,
            hosts=hosts,
        )

        return allowlist_destinations
