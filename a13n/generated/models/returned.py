from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Returned")


@_attrs_define(repr=False)
class Returned:
    """A JSON tool result. Built-in question values are validated by the Harness.

    Attributes:
        status (Literal['returned']):
        value (Any):
    """

    status: Literal["returned"] = _attrs_field(default="returned", kw_only=True)
    value: Any

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")
        if status != "returned" or type(status) is not str:
            raise ValueError("status does not match its Service const")
        status = cast(Literal["returned"], status)

        value = d.pop("value")

        returned = cls(
            status=status,
            value=value,
        )

        return returned
