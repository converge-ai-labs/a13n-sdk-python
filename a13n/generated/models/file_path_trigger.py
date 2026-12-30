from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="FilePathTrigger")


@_attrs_define(repr=False)
class FilePathTrigger:
    """Match a logical path or a glob anchored by a literal component.

    Attributes:
        kind (Literal['file_path']):
        path (str):
        alias (None | str | Omit):
    """

    kind: Literal["file_path"]
    path: str
    alias: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        path = self.path

        alias: str | Omit | None
        if isinstance(self.alias, Omit):
            alias = OMIT
        else:
            alias = self.alias

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "path": path,
            }
        )
        if alias is not OMIT:
            field_dict["alias"] = alias

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "file_path" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["file_path"], kind)

        path = d.pop("path")

        def _parse_alias(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        alias = _parse_alias(d.pop("alias", OMIT))

        file_path_trigger = cls(
            kind=kind,
            path=path,
            alias=alias,
        )

        return file_path_trigger
