from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.assessment import Assessment
from ..types import OMIT, Omit

T = TypeVar("T", bound="FindingUpdate")


@_attrs_define(repr=False)
class FindingUpdate:
    """
    Attributes:
        assessment (Assessment | Omit):
        assessment_note (None | str | Omit):
        closed (bool | Omit):
    """

    assessment: Assessment | Omit = OMIT
    assessment_note: str | Omit | None = OMIT
    closed: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        assessment: str | Omit = OMIT
        if not isinstance(self.assessment, Omit):
            assessment = self.assessment.value

        assessment_note: str | Omit | None
        if isinstance(self.assessment_note, Omit):
            assessment_note = OMIT
        else:
            assessment_note = self.assessment_note

        closed = self.closed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if assessment is not OMIT:
            field_dict["assessment"] = assessment
        if assessment_note is not OMIT:
            field_dict["assessment_note"] = assessment_note
        if closed is not OMIT:
            field_dict["closed"] = closed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _assessment = d.pop("assessment", OMIT)
        assessment: Assessment | Omit
        if isinstance(_assessment, Omit):
            assessment = OMIT
        else:
            assessment = Assessment(_assessment)

        def _parse_assessment_note(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        assessment_note = _parse_assessment_note(d.pop("assessment_note", OMIT))

        closed = d.pop("closed", OMIT)

        finding_update = cls(
            assessment=assessment,
            assessment_note=assessment_note,
            closed=closed,
        )

        return finding_update
