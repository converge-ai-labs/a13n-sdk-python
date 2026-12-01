from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.memory_record_provenance import MemoryRecordProvenance


T = TypeVar("T", bound="MemoryRecordView")


@_attrs_define(repr=False)
class MemoryRecordView:
    """A record as the memory's provider returns it; `score` is its similarity to a search query.

    Attributes:
        id (str):
        text (str):
        provenance (MemoryRecordProvenance | None | Omit):
        score (float | None | Omit):
        updated_at (datetime.datetime | None | Omit):
    """

    id: str
    text: str
    provenance: MemoryRecordProvenance | Omit | None = OMIT
    score: float | Omit | None = OMIT
    updated_at: datetime.datetime | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.memory_record_provenance import MemoryRecordProvenance

        id = self.id

        text = self.text

        provenance: dict[str, Any] | Omit | None
        if isinstance(self.provenance, Omit):
            provenance = OMIT
        elif isinstance(self.provenance, MemoryRecordProvenance):
            provenance = self.provenance.to_dict()
        else:
            provenance = self.provenance

        score: float | Omit | None
        if isinstance(self.score, Omit):
            score = OMIT
        else:
            score = self.score

        updated_at: str | Omit | None
        if isinstance(self.updated_at, Omit):
            updated_at = OMIT
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "text": text,
            }
        )
        if provenance is not OMIT:
            field_dict["provenance"] = provenance
        if score is not OMIT:
            field_dict["score"] = score
        if updated_at is not OMIT:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_record_provenance import MemoryRecordProvenance

        d = dict(src_dict)
        id = d.pop("id")

        text = d.pop("text")

        def _parse_provenance(data: object) -> MemoryRecordProvenance | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provenance_type_0 = MemoryRecordProvenance.from_dict(data)

                return provenance_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MemoryRecordProvenance | Omit | None, data)

        provenance = _parse_provenance(d.pop("provenance", OMIT))

        def _parse_score(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        score = _parse_score(d.pop("score", OMIT))

        def _parse_updated_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        updated_at = _parse_updated_at(d.pop("updated_at", OMIT))

        memory_record_view = cls(
            id=id,
            text=text,
            provenance=provenance,
            score=score,
            updated_at=updated_at,
        )

        memory_record_view.additional_properties = d
        return memory_record_view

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
