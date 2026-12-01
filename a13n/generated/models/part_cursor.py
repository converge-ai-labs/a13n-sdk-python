from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.part_cursor_kind import PartCursorKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.citation import Citation


T = TypeVar("T", bound="PartCursor")


@_attrs_define(repr=False)
class PartCursor:
    """
    Attributes:
        kind (PartCursorKind):
        part_id (str):
        citations (list[Citation] | Omit):
        emitted_content (bool | Omit):
        emitted_signature (bool | Omit):
        tool_name (None | str | Omit):
    """

    kind: PartCursorKind
    part_id: str
    citations: list[Citation] | Omit = OMIT
    emitted_content: bool | Omit = OMIT
    emitted_signature: bool | Omit = OMIT
    tool_name: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        part_id = self.part_id

        citations: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.citations, Omit):
            citations = []
            for citations_item_data in self.citations:
                citations_item = citations_item_data.to_dict()
                citations.append(citations_item)

        emitted_content = self.emitted_content

        emitted_signature = self.emitted_signature

        tool_name: str | Omit | None
        if isinstance(self.tool_name, Omit):
            tool_name = OMIT
        else:
            tool_name = self.tool_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "part_id": part_id,
            }
        )
        if citations is not OMIT:
            field_dict["citations"] = citations
        if emitted_content is not OMIT:
            field_dict["emitted_content"] = emitted_content
        if emitted_signature is not OMIT:
            field_dict["emitted_signature"] = emitted_signature
        if tool_name is not OMIT:
            field_dict["tool_name"] = tool_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.citation import Citation

        d = dict(src_dict)
        kind = PartCursorKind(d.pop("kind"))

        part_id = d.pop("part_id")

        _citations = d.pop("citations", OMIT)
        citations: list[Citation] | Omit = OMIT
        if _citations is not OMIT:
            citations = []
            for citations_item_data in _citations:
                citations_item = Citation.from_dict(citations_item_data)

                citations.append(citations_item)

        emitted_content = d.pop("emitted_content", OMIT)

        emitted_signature = d.pop("emitted_signature", OMIT)

        def _parse_tool_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        tool_name = _parse_tool_name(d.pop("tool_name", OMIT))

        part_cursor = cls(
            kind=kind,
            part_id=part_id,
            citations=citations,
            emitted_content=emitted_content,
            emitted_signature=emitted_signature,
            tool_name=tool_name,
        )

        part_cursor.additional_properties = d
        return part_cursor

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
