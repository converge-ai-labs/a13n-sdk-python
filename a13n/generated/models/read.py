from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.read_encoding import ReadEncoding
from ..types import OMIT, Omit

T = TypeVar("T", bound="Read")


@_attrs_define(repr=False)
class Read:
    """
    Attributes:
        action (Literal['read']):
        environment_id (str):
        path (str):
        binding (None | str | Omit):
        encoding (ReadEncoding | Omit):
    """

    action: Literal["read"]
    environment_id: str
    path: str
    binding: str | Omit | None = OMIT
    encoding: ReadEncoding | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        environment_id = self.environment_id

        path = self.path

        binding: str | Omit | None
        if isinstance(self.binding, Omit):
            binding = OMIT
        else:
            binding = self.binding

        encoding: str | Omit = OMIT
        if not isinstance(self.encoding, Omit):
            encoding = self.encoding.value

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
        if encoding is not OMIT:
            field_dict["encoding"] = encoding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")
        if action != "read" or type(action) is not str:
            raise ValueError("action does not match its Service const")
        action = cast(Literal["read"], action)

        environment_id = d.pop("environment_id")

        path = d.pop("path")

        def _parse_binding(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        binding = _parse_binding(d.pop("binding", OMIT))

        _encoding = d.pop("encoding", OMIT)
        encoding: ReadEncoding | Omit
        if isinstance(_encoding, Omit):
            encoding = OMIT
        else:
            encoding = ReadEncoding(_encoding)

        read = cls(
            action=action,
            environment_id=environment_id,
            path=path,
            binding=binding,
            encoding=encoding,
        )

        return read
