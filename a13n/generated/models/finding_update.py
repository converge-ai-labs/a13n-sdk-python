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
        assessment (Assessment | None | Omit):
        assessment_note (None | str | Omit):
        closed (bool | None | Omit):
    """

    assessment: Assessment | Omit | None = OMIT
    assessment_note: str | Omit | None = OMIT
    closed: bool | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        assessment: str | Omit | None
        if isinstance(self.assessment, Omit):
            assessment = OMIT
        elif isinstance(self.assessment, Assessment):
            assessment = self.assessment.value
        else:
            assessment = self.assessment

        assessment_note: str | Omit | None
        if isinstance(self.assessment_note, Omit):
            assessment_note = OMIT
        else:
            assessment_note = self.assessment_note

        closed: bool | Omit | None
        if isinstance(self.closed, Omit):
            closed = OMIT
        else:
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

        def _parse_assessment(data: object) -> Assessment | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_type_0 = Assessment(data)

                return assessment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Assessment | Omit | None, data)

        assessment = _parse_assessment(d.pop("assessment", OMIT))

        def _parse_assessment_note(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        assessment_note = _parse_assessment_note(d.pop("assessment_note", OMIT))

        def _parse_closed(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        closed = _parse_closed(d.pop("closed", OMIT))

        finding_update = cls(
            assessment=assessment,
            assessment_note=assessment_note,
            closed=closed,
        )

        return finding_update
