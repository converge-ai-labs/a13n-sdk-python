from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="FilePathTrigger")


@_attrs_define(repr=False)
class FilePathTrigger:
    """Match a logical path or a glob anchored by a literal component.

    Attributes:
        kind (Literal['file_path']):
        path (str):
    """

    kind: Literal["file_path"]
    path: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        path = self.path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "file_path" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["file_path"], kind)

        path = d.pop("path")

        file_path_trigger = cls(
            kind=kind,
            path=path,
        )

        return file_path_trigger
