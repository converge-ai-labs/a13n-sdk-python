from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.memory_access import MemoryAccess
from ..types import OMIT, Omit

T = TypeVar("T", bound="MemoryMountUpdate")


@_attrs_define(repr=False)
class MemoryMountUpdate:
    """Fields left out stay unchanged.

    Attributes:
        access (MemoryAccess | None | Omit):
        recall (bool | None | Omit):
    """

    access: MemoryAccess | Omit | None = OMIT
    recall: bool | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        access: str | Omit | None
        if isinstance(self.access, Omit):
            access = OMIT
        elif isinstance(self.access, MemoryAccess):
            access = self.access.value
        else:
            access = self.access

        recall: bool | Omit | None
        if isinstance(self.recall, Omit):
            recall = OMIT
        else:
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

        def _parse_access(data: object) -> MemoryAccess | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_type_0 = MemoryAccess(data)

                return access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MemoryAccess | Omit | None, data)

        access = _parse_access(d.pop("access", OMIT))

        def _parse_recall(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        recall = _parse_recall(d.pop("recall", OMIT))

        memory_mount_update = cls(
            access=access,
            recall=recall,
        )

        return memory_mount_update
