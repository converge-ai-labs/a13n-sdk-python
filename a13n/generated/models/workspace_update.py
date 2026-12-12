from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="WorkspaceUpdate")


@_attrs_define(repr=False)
class WorkspaceUpdate:
    """
    Attributes:
        name (str | Omit):
    """

    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", OMIT)

        workspace_update = cls(
            name=name,
        )

        return workspace_update
