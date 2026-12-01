from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="DocumentCitationSource")


@_attrs_define(repr=False)
class DocumentCitationSource:
    """
    Attributes:
        document_id (None | str | Omit):
        excerpts (list[str] | Omit):
        kind (Literal['document'] | Omit):
        title (None | str | Omit):
    """

    document_id: str | Omit | None = OMIT
    excerpts: list[str] | Omit = OMIT
    kind: Literal["document"] | Omit = OMIT
    title: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        document_id: str | Omit | None
        if isinstance(self.document_id, Omit):
            document_id = OMIT
        else:
            document_id = self.document_id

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

        field_dict.update({})
        if document_id is not OMIT:
            field_dict["document_id"] = document_id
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

        def _parse_document_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        document_id = _parse_document_id(d.pop("document_id", OMIT))

        excerpts = cast(list[str], d.pop("excerpts", OMIT))

        kind = cast(Literal["document"] | Omit, d.pop("kind", OMIT))
        if kind != "document" and not isinstance(kind, Omit):
            raise ValueError(f"kind must match const 'document', got '{kind}'")

        def _parse_title(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        title = _parse_title(d.pop("title", OMIT))

        document_citation_source = cls(
            document_id=document_id,
            excerpts=excerpts,
            kind=kind,
            title=title,
        )

        return document_citation_source
