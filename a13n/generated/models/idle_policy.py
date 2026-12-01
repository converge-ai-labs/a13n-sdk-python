from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="IdlePolicy")


@_attrs_define(repr=False)
class IdlePolicy:
    """Idle stop and deletion thresholds in seconds. Null disables the corresponding timer.

    Attributes:
        delete_after_seconds (int | None | Omit):
        stop_after_seconds (int | None | Omit):
    """

    delete_after_seconds: int | Omit | None = OMIT
    stop_after_seconds: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        delete_after_seconds: int | Omit | None
        if isinstance(self.delete_after_seconds, Omit):
            delete_after_seconds = OMIT
        else:
            delete_after_seconds = self.delete_after_seconds

        stop_after_seconds: int | Omit | None
        if isinstance(self.stop_after_seconds, Omit):
            stop_after_seconds = OMIT
        else:
            stop_after_seconds = self.stop_after_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if delete_after_seconds is not OMIT:
            field_dict["delete_after_seconds"] = delete_after_seconds
        if stop_after_seconds is not OMIT:
            field_dict["stop_after_seconds"] = stop_after_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_delete_after_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        delete_after_seconds = _parse_delete_after_seconds(d.pop("delete_after_seconds", OMIT))

        def _parse_stop_after_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        stop_after_seconds = _parse_stop_after_seconds(d.pop("stop_after_seconds", OMIT))

        idle_policy = cls(
            delete_after_seconds=delete_after_seconds,
            stop_after_seconds=stop_after_seconds,
        )

        return idle_policy
