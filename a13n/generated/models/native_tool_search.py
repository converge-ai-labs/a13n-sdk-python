from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.automatic_tool_search import AutomaticToolSearch


T = TypeVar("T", bound="NativeToolSearch")


@_attrs_define(repr=False)
class NativeToolSearch:
    """Ungrouped native discovery of selected Service tools; plugins keep their own settings.

    Attributes:
        mode (Literal['native']):
        sources (AutomaticToolSearch | Omit): Select Service-owned sources for on-demand discovery.
    """

    mode: Literal["native"]
    sources: AutomaticToolSearch | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        sources: dict[str, Any] | Omit = OMIT
        if not isinstance(self.sources, Omit):
            sources = self.sources.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
            }
        )
        if sources is not OMIT:
            field_dict["sources"] = sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automatic_tool_search import AutomaticToolSearch

        d = dict(src_dict)
        mode = d.pop("mode")
        if mode != "native" or type(mode) is not str:
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["native"], mode)

        _sources = d.pop("sources", OMIT)
        sources: AutomaticToolSearch | Omit
        if isinstance(_sources, Omit):
            sources = OMIT
        else:
            sources = AutomaticToolSearch.from_dict(_sources)

        native_tool_search = cls(
            mode=mode,
            sources=sources,
        )

        return native_tool_search
