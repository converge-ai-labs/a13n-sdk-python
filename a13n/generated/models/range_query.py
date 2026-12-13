from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="RangeQuery")


@_attrs_define(repr=False)
class RangeQuery:
    """
    Attributes:
        end (float):
        expression (str):
        start (float):
        step (float):
        kind (Literal['range'] | Omit):
    """

    end: float
    expression: str
    start: float
    step: float
    kind: Literal["range"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        expression = self.expression

        start = self.start

        step = self.step

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "end": end,
                "expression": expression,
                "start": start,
                "step": step,
            }
        )
        if kind is not OMIT:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end = d.pop("end")

        expression = d.pop("expression")

        start = d.pop("start")

        step = d.pop("step")

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "range" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["range"] | Omit, kind)

        range_query = cls(
            end=end,
            expression=expression,
            start=start,
            step=step,
            kind=kind,
        )

        return range_query
