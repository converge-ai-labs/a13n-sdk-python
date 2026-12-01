from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.pressure_level import PressureLevel


T = TypeVar("T", bound="Pressure")


@_attrs_define(repr=False)
class Pressure:
    """
    Attributes:
        full (None | PressureLevel | Omit):
        some (None | PressureLevel | Omit):
    """

    full: PressureLevel | Omit | None = OMIT
    some: PressureLevel | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.pressure_level import PressureLevel

        full: dict[str, Any] | Omit | None
        if isinstance(self.full, Omit):
            full = OMIT
        elif isinstance(self.full, PressureLevel):
            full = self.full.to_dict()
        else:
            full = self.full

        some: dict[str, Any] | Omit | None
        if isinstance(self.some, Omit):
            some = OMIT
        elif isinstance(self.some, PressureLevel):
            some = self.some.to_dict()
        else:
            some = self.some

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if full is not OMIT:
            field_dict["full"] = full
        if some is not OMIT:
            field_dict["some"] = some

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pressure_level import PressureLevel

        d = dict(src_dict)

        def _parse_full(data: object) -> PressureLevel | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                full_type_0 = PressureLevel.from_dict(data)

                return full_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(PressureLevel | Omit | None, data)

        full = _parse_full(d.pop("full", OMIT))

        def _parse_some(data: object) -> PressureLevel | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                some_type_0 = PressureLevel.from_dict(data)

                return some_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(PressureLevel | Omit | None, data)

        some = _parse_some(d.pop("some", OMIT))

        pressure = cls(
            full=full,
            some=some,
        )

        return pressure
