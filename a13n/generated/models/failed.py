from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Failed")


@_attrs_define(repr=False)
class Failed:
    """An explicit external tool failure, including an intentional unanswered question.

    Attributes:
        message (str):
        status (Literal['failed']):
    """

    message: str
    status: Literal["failed"] = _attrs_field(default="failed", kw_only=True)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        status = d.pop("status")
        if status != "failed" or type(status) is not str:
            raise ValueError("status does not match its Service const")
        status = cast(Literal["failed"], status)

        failed = cls(
            message=message,
            status=status,
        )

        return failed
