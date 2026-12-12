from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispatch_outcome import DispatchOutcome

if TYPE_CHECKING:
    from ..models.analysis import Analysis


T = TypeVar("T", bound="AutomationStatus")


@_attrs_define(repr=False)
class AutomationStatus:
    """
    Attributes:
        last_analysis (Analysis | None):
        last_dispatch_outcome (DispatchOutcome | None):
        last_successful_analysis_id (None | str):
        next_due_at (datetime.datetime | None):
        watermark (datetime.datetime | None):
    """

    last_analysis: Analysis | None
    last_dispatch_outcome: DispatchOutcome | None
    last_successful_analysis_id: str | None
    next_due_at: datetime.datetime | None
    watermark: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis import Analysis

        last_analysis: dict[str, Any] | None
        if isinstance(self.last_analysis, Analysis):
            last_analysis = self.last_analysis.to_dict()
        else:
            last_analysis = self.last_analysis

        last_dispatch_outcome: str | None
        if isinstance(self.last_dispatch_outcome, DispatchOutcome):
            last_dispatch_outcome = self.last_dispatch_outcome.value
        else:
            last_dispatch_outcome = self.last_dispatch_outcome

        last_successful_analysis_id: str | None
        last_successful_analysis_id = self.last_successful_analysis_id

        next_due_at: str | None
        if isinstance(self.next_due_at, datetime.datetime):
            next_due_at = self.next_due_at.isoformat()
        else:
            next_due_at = self.next_due_at

        watermark: str | None
        if isinstance(self.watermark, datetime.datetime):
            watermark = self.watermark.isoformat()
        else:
            watermark = self.watermark

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "last_analysis": last_analysis,
                "last_dispatch_outcome": last_dispatch_outcome,
                "last_successful_analysis_id": last_successful_analysis_id,
                "next_due_at": next_due_at,
                "watermark": watermark,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analysis import Analysis

        d = dict(src_dict)

        def _parse_last_analysis(data: object) -> Analysis | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_analysis_type_0 = Analysis.from_dict(data)

                return last_analysis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Analysis | None, data)

        last_analysis = _parse_last_analysis(d.pop("last_analysis"))

        def _parse_last_dispatch_outcome(data: object) -> DispatchOutcome | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_dispatch_outcome_type_0 = DispatchOutcome(data)

                return last_dispatch_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DispatchOutcome | None, data)

        last_dispatch_outcome = _parse_last_dispatch_outcome(d.pop("last_dispatch_outcome"))

        def _parse_last_successful_analysis_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        last_successful_analysis_id = _parse_last_successful_analysis_id(d.pop("last_successful_analysis_id"))

        def _parse_next_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_due_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_due_at = _parse_next_due_at(d.pop("next_due_at"))

        def _parse_watermark(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                watermark_type_0 = datetime.datetime.fromisoformat(data)

                return watermark_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        watermark = _parse_watermark(d.pop("watermark"))

        automation_status = cls(
            last_analysis=last_analysis,
            last_dispatch_outcome=last_dispatch_outcome,
            last_successful_analysis_id=last_successful_analysis_id,
            next_due_at=next_due_at,
            watermark=watermark,
        )

        automation_status.additional_properties = d
        return automation_status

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
