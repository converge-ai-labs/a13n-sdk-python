from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="IsolatedSkillSync")


@_attrs_define(repr=False)
class IsolatedSkillSync:
    """Reuse immutable package directories, with a soft count budget.

    Attributes:
        cache_count (int | Omit):
        mode (Literal['isolated'] | Omit):
    """

    cache_count: int | Omit = OMIT
    mode: Literal["isolated"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        cache_count = self.cache_count

        mode = self.mode

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cache_count is not OMIT:
            field_dict["cache_count"] = cache_count
        if mode is not OMIT:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cache_count = d.pop("cache_count", OMIT)

        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "isolated" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["isolated"] | Omit, mode)

        isolated_skill_sync = cls(
            cache_count=cache_count,
            mode=mode,
        )

        return isolated_skill_sync
