from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="Deny")


@_attrs_define(repr=False)
class Deny:
    """
    Attributes:
        action (Literal['deny']):
        reason (None | str | Omit):
    """

    action: Literal["deny"] = _attrs_field(default="deny", kw_only=True)
    reason: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        reason: str | Omit | None
        if isinstance(self.reason, Omit):
            reason = OMIT
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )
        if reason is not OMIT:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")
        if action != "deny" or type(action) is not str:
            raise ValueError("action does not match its Service const")
        action = cast(Literal["deny"], action)

        def _parse_reason(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        reason = _parse_reason(d.pop("reason", OMIT))

        deny = cls(
            action=action,
            reason=reason,
        )

        return deny
