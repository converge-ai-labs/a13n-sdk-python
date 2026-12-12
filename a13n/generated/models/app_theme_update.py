from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AppThemeUpdate")


@_attrs_define(repr=False)
class AppThemeUpdate:
    """
    Attributes:
        default_theme (None | str | Omit):
    """

    default_theme: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        default_theme: str | Omit | None
        if isinstance(self.default_theme, Omit):
            default_theme = OMIT
        else:
            default_theme = self.default_theme

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if default_theme is not OMIT:
            field_dict["default_theme"] = default_theme

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_default_theme(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        default_theme = _parse_default_theme(d.pop("default_theme", OMIT))

        app_theme_update = cls(
            default_theme=default_theme,
        )

        return app_theme_update
