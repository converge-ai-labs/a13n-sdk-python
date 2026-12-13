from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="Browse")


@_attrs_define(repr=False)
class Browse:
    """
    Attributes:
        action (Literal['list']):
        environment_id (str):
        path (str):
        binding (None | str | Omit):
        offset (int | Omit):
    """

    action: Literal["list"]
    environment_id: str
    path: str
    binding: str | Omit | None = OMIT
    offset: int | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        environment_id = self.environment_id

        path = self.path

        binding: str | Omit | None
        if isinstance(self.binding, Omit):
            binding = OMIT
        else:
            binding = self.binding

        offset = self.offset

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "environment_id": environment_id,
                "path": path,
            }
        )
        if binding is not OMIT:
            field_dict["binding"] = binding
        if offset is not OMIT:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")
        if action != "list" or type(action) is not str:
            raise ValueError("action does not match its Service const")
        action = cast(Literal["list"], action)

        environment_id = d.pop("environment_id")

        path = d.pop("path")

        def _parse_binding(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        binding = _parse_binding(d.pop("binding", OMIT))

        offset = d.pop("offset", OMIT)

        browse = cls(
            action=action,
            environment_id=environment_id,
            path=path,
            binding=binding,
            offset=offset,
        )

        return browse
