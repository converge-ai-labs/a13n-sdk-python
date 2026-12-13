from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ToolSearchConfig")


@_attrs_define(repr=False)
class ToolSearchConfig:
    """Names and bounded discovery settings for one Agent's proxy surface.

    Attributes:
        call_name (str | Omit):
        describe_name (str | Omit):
        groups_name (str | Omit):
        list_name (str | Omit):
        max_results (int | Omit):
        max_search_bytes (int | Omit):
        mode (Literal['proxy'] | Omit):
        search_name (str | Omit):
    """

    call_name: str | Omit = OMIT
    describe_name: str | Omit = OMIT
    groups_name: str | Omit = OMIT
    list_name: str | Omit = OMIT
    max_results: int | Omit = OMIT
    max_search_bytes: int | Omit = OMIT
    mode: Literal["proxy"] | Omit = OMIT
    search_name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        call_name = self.call_name

        describe_name = self.describe_name

        groups_name = self.groups_name

        list_name = self.list_name

        max_results = self.max_results

        max_search_bytes = self.max_search_bytes

        mode = self.mode

        search_name = self.search_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if call_name is not OMIT:
            field_dict["call_name"] = call_name
        if describe_name is not OMIT:
            field_dict["describe_name"] = describe_name
        if groups_name is not OMIT:
            field_dict["groups_name"] = groups_name
        if list_name is not OMIT:
            field_dict["list_name"] = list_name
        if max_results is not OMIT:
            field_dict["max_results"] = max_results
        if max_search_bytes is not OMIT:
            field_dict["max_search_bytes"] = max_search_bytes
        if mode is not OMIT:
            field_dict["mode"] = mode
        if search_name is not OMIT:
            field_dict["search_name"] = search_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_name = d.pop("call_name", OMIT)

        describe_name = d.pop("describe_name", OMIT)

        groups_name = d.pop("groups_name", OMIT)

        list_name = d.pop("list_name", OMIT)

        max_results = d.pop("max_results", OMIT)

        max_search_bytes = d.pop("max_search_bytes", OMIT)

        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "proxy" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["proxy"] | Omit, mode)

        search_name = d.pop("search_name", OMIT)

        tool_search_config = cls(
            call_name=call_name,
            describe_name=describe_name,
            groups_name=groups_name,
            list_name=list_name,
            max_results=max_results,
            max_search_bytes=max_search_bytes,
            mode=mode,
            search_name=search_name,
        )

        return tool_search_config
