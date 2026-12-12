from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.direct_arguments_arguments import DirectArgumentsArguments


T = TypeVar("T", bound="DirectArguments")


@_attrs_define(repr=False)
class DirectArguments:
    """
    Attributes:
        arguments (DirectArgumentsArguments):
    """

    arguments: DirectArgumentsArguments

    def to_dict(self) -> dict[str, Any]:
        arguments = self.arguments.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "arguments": arguments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_arguments_arguments import DirectArgumentsArguments

        d = dict(src_dict)
        arguments = DirectArgumentsArguments.from_dict(d.pop("arguments"))

        direct_arguments = cls(
            arguments=arguments,
        )

        return direct_arguments
