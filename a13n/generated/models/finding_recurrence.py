from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.evidence import Evidence


T = TypeVar("T", bound="FindingRecurrence")


@_attrs_define(repr=False)
class FindingRecurrence:
    """
    Attributes:
        created_at (datetime.datetime):
        evidence (Evidence):
        finding_id (str):
        id (str):
        note (str):
        reopened (bool):
        source_analysis_id (str):
    """

    created_at: datetime.datetime
    evidence: Evidence
    finding_id: str
    id: str
    note: str
    reopened: bool
    source_analysis_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        evidence = self.evidence.to_dict()

        finding_id = self.finding_id

        id = self.id

        note = self.note

        reopened = self.reopened

        source_analysis_id = self.source_analysis_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "evidence": evidence,
                "finding_id": finding_id,
                "id": id,
                "note": note,
                "reopened": reopened,
                "source_analysis_id": source_analysis_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evidence import Evidence

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        evidence = Evidence.from_dict(d.pop("evidence"))

        finding_id = d.pop("finding_id")

        id = d.pop("id")

        note = d.pop("note")

        reopened = d.pop("reopened")

        source_analysis_id = d.pop("source_analysis_id")

        finding_recurrence = cls(
            created_at=created_at,
            evidence=evidence,
            finding_id=finding_id,
            id=id,
            note=note,
            reopened=reopened,
            source_analysis_id=source_analysis_id,
        )

        finding_recurrence.additional_properties = d
        return finding_recurrence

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
