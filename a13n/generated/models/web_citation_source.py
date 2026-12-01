from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="WebCitationSource")


@_attrs_define(repr=False)
class WebCitationSource:
    """
    Attributes:
        url (str):
        excerpts (list[str] | Omit):
        kind (Literal['web'] | Omit):
        title (None | str | Omit):
    """

    url: str
    excerpts: list[str] | Omit = OMIT
    kind: Literal["web"] | Omit = OMIT
    title: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        excerpts: list[str] | Omit = OMIT
        if not isinstance(self.excerpts, Omit):
            excerpts = self.excerpts

        kind = self.kind

        title: str | Omit | None
        if isinstance(self.title, Omit):
            title = OMIT
        else:
            title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
            }
        )
        if excerpts is not OMIT:
            field_dict["excerpts"] = excerpts
        if kind is not OMIT:
            field_dict["kind"] = kind
        if title is not OMIT:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        excerpts = cast(list[str], d.pop("excerpts", OMIT))

        kind = cast(Literal["web"] | Omit, d.pop("kind", OMIT))
        if kind != "web" and not isinstance(kind, Omit):
            raise ValueError(f"kind must match const 'web', got '{kind}'")

        def _parse_title(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        title = _parse_title(d.pop("title", OMIT))

        web_citation_source = cls(
            url=url,
            excerpts=excerpts,
            kind=kind,
            title=title,
        )

        return web_citation_source
