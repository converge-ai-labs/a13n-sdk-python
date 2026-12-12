from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.theme_view import ThemeView


T = TypeVar("T", bound="FrontendView")


@_attrs_define(repr=False)
class FrontendView:
    """
    Attributes:
        bridge (int):
        styles (list[str]):
        entry (None | str | Omit):
        themes (list[ThemeView] | Omit):
    """

    bridge: int
    styles: list[str]
    entry: str | Omit | None = OMIT
    themes: list[ThemeView] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bridge = self.bridge

        styles = self.styles

        entry: str | Omit | None
        if isinstance(self.entry, Omit):
            entry = OMIT
        else:
            entry = self.entry

        themes: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.themes, Omit):
            themes = []
            for themes_item_data in self.themes:
                themes_item = themes_item_data.to_dict()
                themes.append(themes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bridge": bridge,
                "styles": styles,
            }
        )
        if entry is not OMIT:
            field_dict["entry"] = entry
        if themes is not OMIT:
            field_dict["themes"] = themes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.theme_view import ThemeView

        d = dict(src_dict)
        bridge = d.pop("bridge")

        styles = cast(list[str], d.pop("styles"))

        def _parse_entry(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        entry = _parse_entry(d.pop("entry", OMIT))

        _themes = d.pop("themes", OMIT)
        themes: list[ThemeView] | Omit = OMIT
        if _themes is not OMIT:
            themes = []
            for themes_item_data in _themes:
                themes_item = ThemeView.from_dict(themes_item_data)

                themes.append(themes_item)

        frontend_view = cls(
            bridge=bridge,
            styles=styles,
            entry=entry,
            themes=themes,
        )

        frontend_view.additional_properties = d
        return frontend_view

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
