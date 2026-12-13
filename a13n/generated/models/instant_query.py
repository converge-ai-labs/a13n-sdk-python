from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="InstantQuery")


@_attrs_define(repr=False)
class InstantQuery:
    """
    Attributes:
        expression (str):
        kind (Literal['instant'] | Omit):
        time (float | None | Omit):
    """

    expression: str
    kind: Literal["instant"] | Omit = OMIT
    time: float | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        expression = self.expression

        kind = self.kind

        time: float | Omit | None
        if isinstance(self.time, Omit):
            time = OMIT
        else:
            time = self.time

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
            }
        )
        if kind is not OMIT:
            field_dict["kind"] = kind
        if time is not OMIT:
            field_dict["time"] = time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expression = d.pop("expression")

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "instant" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["instant"] | Omit, kind)

        def _parse_time(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        time = _parse_time(d.pop("time", OMIT))

        instant_query = cls(
            expression=expression,
            kind=kind,
            time=time,
        )

        return instant_query
