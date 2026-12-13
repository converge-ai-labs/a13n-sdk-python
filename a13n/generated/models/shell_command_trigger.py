from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ShellCommandTrigger")


@_attrs_define(repr=False)
class ShellCommandTrigger:
    """Match the executable basename and an optional literal argument prefix.

    Attributes:
        executable (str):
        kind (Literal['shell_command']):
        subcommands (list[str] | Omit):
    """

    executable: str
    kind: Literal["shell_command"]
    subcommands: list[str] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        executable = self.executable

        kind = self.kind

        subcommands: list[str] | Omit = OMIT
        if not isinstance(self.subcommands, Omit):
            subcommands = self.subcommands

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "executable": executable,
                "kind": kind,
            }
        )
        if subcommands is not OMIT:
            field_dict["subcommands"] = subcommands

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        executable = d.pop("executable")

        kind = d.pop("kind")
        if kind != "shell_command" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["shell_command"], kind)

        subcommands = cast(list[str], d.pop("subcommands", OMIT))

        shell_command_trigger = cls(
            executable=executable,
            kind=kind,
            subcommands=subcommands,
        )

        return shell_command_trigger
