from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.tool_review_rule_on_flagged_type_0 import ToolReviewRuleOnFlaggedType0
from ..models.tool_risk_level import ToolRiskLevel
from ..types import OMIT, Omit

T = TypeVar("T", bound="ToolReviewRule")


@_attrs_define(repr=False)
class ToolReviewRule:
    """A matching rule overrides the supplied fields of the global policy.

    Attributes:
        on_flagged (None | ToolReviewRuleOnFlaggedType0 | Omit):
        risk_threshold (None | ToolRiskLevel | Omit):
    """

    on_flagged: ToolReviewRuleOnFlaggedType0 | Omit | None = OMIT
    risk_threshold: ToolRiskLevel | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        on_flagged: str | Omit | None
        if isinstance(self.on_flagged, Omit):
            on_flagged = OMIT
        elif isinstance(self.on_flagged, ToolReviewRuleOnFlaggedType0):
            on_flagged = self.on_flagged.value
        else:
            on_flagged = self.on_flagged

        risk_threshold: str | Omit | None
        if isinstance(self.risk_threshold, Omit):
            risk_threshold = OMIT
        elif isinstance(self.risk_threshold, ToolRiskLevel):
            risk_threshold = self.risk_threshold.value
        else:
            risk_threshold = self.risk_threshold

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if on_flagged is not OMIT:
            field_dict["on_flagged"] = on_flagged
        if risk_threshold is not OMIT:
            field_dict["risk_threshold"] = risk_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_on_flagged(data: object) -> ToolReviewRuleOnFlaggedType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                on_flagged_type_0 = ToolReviewRuleOnFlaggedType0(data)

                return on_flagged_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ToolReviewRuleOnFlaggedType0 | Omit | None, data)

        on_flagged = _parse_on_flagged(d.pop("on_flagged", OMIT))

        def _parse_risk_threshold(data: object) -> ToolRiskLevel | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                risk_threshold_type_0 = ToolRiskLevel(data)

                return risk_threshold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ToolRiskLevel | Omit | None, data)

        risk_threshold = _parse_risk_threshold(d.pop("risk_threshold", OMIT))

        tool_review_rule = cls(
            on_flagged=on_flagged,
            risk_threshold=risk_threshold,
        )

        return tool_review_rule
