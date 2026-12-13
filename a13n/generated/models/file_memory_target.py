from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="FileMemoryTarget")


@_attrs_define(repr=False)
class FileMemoryTarget:
    """
    Attributes:
        id (str):
        kind (Literal['memory'] | Omit):
    """

    id: str
    kind: Literal["memory"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )
        if kind is not OMIT:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "memory" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["memory"] | Omit, kind)

        file_memory_target = cls(
            id=id,
            kind=kind,
        )

        return file_memory_target
