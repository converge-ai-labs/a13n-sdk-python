from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.memory_access import MemoryAccess
from ..types import OMIT, Omit

T = TypeVar("T", bound="MemoryMountUpdate")


@_attrs_define(repr=False)
class MemoryMountUpdate:
    """Fields left out stay unchanged.

    Attributes:
        access (MemoryAccess | Omit):
        recall (bool | Omit):
    """

    access: MemoryAccess | Omit = OMIT
    recall: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        access: str | Omit = OMIT
        if not isinstance(self.access, Omit):
            access = self.access.value

        recall = self.recall

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if access is not OMIT:
            field_dict["access"] = access
        if recall is not OMIT:
            field_dict["recall"] = recall

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _access = d.pop("access", OMIT)
        access: MemoryAccess | Omit
        if isinstance(_access, Omit):
            access = OMIT
        else:
            access = MemoryAccess(_access)

        recall = d.pop("recall", OMIT)

        memory_mount_update = cls(
            access=access,
            recall=recall,
        )

        return memory_mount_update
