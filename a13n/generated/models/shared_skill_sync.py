from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="SharedSkillSync")


@_attrs_define(repr=False)
class SharedSkillSync:
    """Publish mutable conventional names; the last completed publication wins.

    Attributes:
        cleanup (bool | Omit):
        mode (Literal['shared'] | Omit):
        overwrite (bool | Omit):
    """

    cleanup: bool | Omit = OMIT
    mode: Literal["shared"] | Omit = OMIT
    overwrite: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        cleanup = self.cleanup

        mode = self.mode

        overwrite = self.overwrite

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cleanup is not OMIT:
            field_dict["cleanup"] = cleanup
        if mode is not OMIT:
            field_dict["mode"] = mode
        if overwrite is not OMIT:
            field_dict["overwrite"] = overwrite

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cleanup = d.pop("cleanup", OMIT)

        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "shared" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["shared"] | Omit, mode)

        overwrite = d.pop("overwrite", OMIT)

        shared_skill_sync = cls(
            cleanup=cleanup,
            mode=mode,
            overwrite=overwrite,
        )

        return shared_skill_sync
