from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Write")


@_attrs_define(repr=False)
class Write:
    """
    Attributes:
        action (Literal['write']):
        binding (str):
        content (str):
        environment_id (str):
        path (str):
        revision (str):
    """

    action: Literal["write"]
    binding: str
    content: str
    environment_id: str
    path: str
    revision: str

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        binding = self.binding

        content = self.content

        environment_id = self.environment_id

        path = self.path

        revision = self.revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "binding": binding,
                "content": content,
                "environment_id": environment_id,
                "path": path,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")
        if action != "write" or type(action) is not str:
            raise ValueError("action does not match its Service const")
        action = cast(Literal["write"], action)

        binding = d.pop("binding")

        content = d.pop("content")

        environment_id = d.pop("environment_id")

        path = d.pop("path")

        revision = d.pop("revision")

        write = cls(
            action=action,
            binding=binding,
            content=content,
            environment_id=environment_id,
            path=path,
            revision=revision,
        )

        return write
