from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.theme_view_appearance import ThemeViewAppearance
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.theme_view_description_type_1 import ThemeViewDescriptionType1
    from ..models.theme_view_label_type_1 import ThemeViewLabelType1


T = TypeVar("T", bound="ThemeView")


@_attrs_define(repr=False)
class ThemeView:
    """
    Attributes:
        id (str):
        label (str | ThemeViewLabelType1):
        stylesheet_url (str):
        appearance (ThemeViewAppearance | Omit):
        description (None | str | ThemeViewDescriptionType1 | Omit):
        favicon_url (None | str | Omit):
        logo_url (None | str | Omit):
        preview (list[str] | Omit):
        title (None | str | Omit):
    """

    id: str
    label: str | ThemeViewLabelType1
    stylesheet_url: str
    appearance: ThemeViewAppearance | Omit = OMIT
    description: str | ThemeViewDescriptionType1 | Omit | None = OMIT
    favicon_url: str | Omit | None = OMIT
    logo_url: str | Omit | None = OMIT
    preview: list[str] | Omit = OMIT
    title: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.theme_view_description_type_1 import ThemeViewDescriptionType1
        from ..models.theme_view_label_type_1 import ThemeViewLabelType1

        id = self.id

        label: dict[str, Any] | str
        if isinstance(self.label, ThemeViewLabelType1):
            label = self.label.to_dict()
        else:
            label = self.label

        stylesheet_url = self.stylesheet_url

        appearance: str | Omit = OMIT
        if not isinstance(self.appearance, Omit):
            appearance = self.appearance.value

        description: dict[str, Any] | str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        elif isinstance(self.description, ThemeViewDescriptionType1):
            description = self.description.to_dict()
        else:
            description = self.description

        favicon_url: str | Omit | None
        if isinstance(self.favicon_url, Omit):
            favicon_url = OMIT
        else:
            favicon_url = self.favicon_url

        logo_url: str | Omit | None
        if isinstance(self.logo_url, Omit):
            logo_url = OMIT
        else:
            logo_url = self.logo_url

        preview: list[str] | Omit = OMIT
        if not isinstance(self.preview, Omit):
            preview = self.preview

        title: str | Omit | None
        if isinstance(self.title, Omit):
            title = OMIT
        else:
            title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "stylesheet_url": stylesheet_url,
            }
        )
        if appearance is not OMIT:
            field_dict["appearance"] = appearance
        if description is not OMIT:
            field_dict["description"] = description
        if favicon_url is not OMIT:
            field_dict["favicon_url"] = favicon_url
        if logo_url is not OMIT:
            field_dict["logo_url"] = logo_url
        if preview is not OMIT:
            field_dict["preview"] = preview
        if title is not OMIT:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.theme_view_description_type_1 import ThemeViewDescriptionType1
        from ..models.theme_view_label_type_1 import ThemeViewLabelType1

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_label(data: object) -> str | ThemeViewLabelType1:
            from a13n._union import choose_union

            branch = choose_union(data, "4714985b1ab5")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                label_type_1 = ThemeViewLabelType1.from_dict(data)

                return label_type_1
            raise ValueError("Value does not match its Service union branch")

        label = _parse_label(d.pop("label"))

        stylesheet_url = d.pop("stylesheet_url")

        _appearance = d.pop("appearance", OMIT)
        appearance: ThemeViewAppearance | Omit
        if isinstance(_appearance, Omit):
            appearance = OMIT
        else:
            appearance = ThemeViewAppearance(_appearance)

        def _parse_description(data: object) -> str | ThemeViewDescriptionType1 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "e7b1574cad98")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                description_type_1 = ThemeViewDescriptionType1.from_dict(data)

                return description_type_1
            raise ValueError("Value does not match its Service union branch")

        description = _parse_description(d.pop("description", OMIT))

        def _parse_favicon_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        favicon_url = _parse_favicon_url(d.pop("favicon_url", OMIT))

        def _parse_logo_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        logo_url = _parse_logo_url(d.pop("logo_url", OMIT))

        preview = cast(list[str], d.pop("preview", OMIT))

        def _parse_title(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        title = _parse_title(d.pop("title", OMIT))

        theme_view = cls(
            id=id,
            label=label,
            stylesheet_url=stylesheet_url,
            appearance=appearance,
            description=description,
            favicon_url=favicon_url,
            logo_url=logo_url,
            preview=preview,
            title=title,
        )

        theme_view.additional_properties = d
        return theme_view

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
