from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.item_kind import ItemKind
from ..models.item_state import ItemState
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.citation import Citation
    from ..models.item_ref_failure_type_0 import ItemRefFailureType0
    from ..models.memory_source import MemorySource


T = TypeVar("T", bound="ItemRef")


@_attrs_define(repr=False)
class ItemRef:
    """The item a live event changed, and its state after the event.

    Attributes:
        id (str):
        kind (ItemKind):
        state (ItemState):
        citations (list[Citation] | None | Omit):
        failure (ItemRefFailureType0 | None | Omit):
        memory_sources (list[MemorySource] | None | Omit):
        ordinal (int | None | Omit):
        response_group (None | str | Omit):
    """

    id: str
    kind: ItemKind
    state: ItemState
    citations: list[Citation] | Omit | None = OMIT
    failure: ItemRefFailureType0 | Omit | None = OMIT
    memory_sources: list[MemorySource] | Omit | None = OMIT
    ordinal: int | Omit | None = OMIT
    response_group: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.item_ref_failure_type_0 import ItemRefFailureType0

        id = self.id

        kind = self.kind.value

        state = self.state.value

        citations: list[dict[str, Any]] | Omit | None
        if isinstance(self.citations, Omit):
            citations = OMIT
        elif isinstance(self.citations, list):
            citations = []
            for citations_type_0_item_data in self.citations:
                citations_type_0_item = citations_type_0_item_data.to_dict()
                citations.append(citations_type_0_item)

        else:
            citations = self.citations

        failure: dict[str, Any] | Omit | None
        if isinstance(self.failure, Omit):
            failure = OMIT
        elif isinstance(self.failure, ItemRefFailureType0):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        memory_sources: list[dict[str, Any]] | Omit | None
        if isinstance(self.memory_sources, Omit):
            memory_sources = OMIT
        elif isinstance(self.memory_sources, list):
            memory_sources = []
            for memory_sources_type_0_item_data in self.memory_sources:
                memory_sources_type_0_item = memory_sources_type_0_item_data.to_dict()
                memory_sources.append(memory_sources_type_0_item)

        else:
            memory_sources = self.memory_sources

        ordinal: int | Omit | None
        if isinstance(self.ordinal, Omit):
            ordinal = OMIT
        else:
            ordinal = self.ordinal

        response_group: str | Omit | None
        if isinstance(self.response_group, Omit):
            response_group = OMIT
        else:
            response_group = self.response_group

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "state": state,
            }
        )
        if citations is not OMIT:
            field_dict["citations"] = citations
        if failure is not OMIT:
            field_dict["failure"] = failure
        if memory_sources is not OMIT:
            field_dict["memory_sources"] = memory_sources
        if ordinal is not OMIT:
            field_dict["ordinal"] = ordinal
        if response_group is not OMIT:
            field_dict["response_group"] = response_group

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.citation import Citation
        from ..models.item_ref_failure_type_0 import ItemRefFailureType0
        from ..models.memory_source import MemorySource

        d = dict(src_dict)
        id = d.pop("id")

        kind = ItemKind(d.pop("kind"))

        state = ItemState(d.pop("state"))

        def _parse_citations(data: object) -> list[Citation] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                citations_type_0 = []
                _citations_type_0 = data
                for citations_type_0_item_data in _citations_type_0:
                    citations_type_0_item = Citation.from_dict(citations_type_0_item_data)

                    citations_type_0.append(citations_type_0_item)

                return citations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Citation] | Omit | None, data)

        citations = _parse_citations(d.pop("citations", OMIT))

        def _parse_failure(data: object) -> ItemRefFailureType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = ItemRefFailureType0.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ItemRefFailureType0 | Omit | None, data)

        failure = _parse_failure(d.pop("failure", OMIT))

        def _parse_memory_sources(data: object) -> list[MemorySource] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                memory_sources_type_0 = []
                _memory_sources_type_0 = data
                for memory_sources_type_0_item_data in _memory_sources_type_0:
                    memory_sources_type_0_item = MemorySource.from_dict(memory_sources_type_0_item_data)

                    memory_sources_type_0.append(memory_sources_type_0_item)

                return memory_sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemorySource] | Omit | None, data)

        memory_sources = _parse_memory_sources(d.pop("memory_sources", OMIT))

        def _parse_ordinal(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        ordinal = _parse_ordinal(d.pop("ordinal", OMIT))

        def _parse_response_group(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        response_group = _parse_response_group(d.pop("response_group", OMIT))

        item_ref = cls(
            id=id,
            kind=kind,
            state=state,
            citations=citations,
            failure=failure,
            memory_sources=memory_sources,
            ordinal=ordinal,
            response_group=response_group,
        )

        item_ref.additional_properties = d
        return item_ref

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
