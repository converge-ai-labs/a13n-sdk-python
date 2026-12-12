from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="InviteLinkRedeem")


@_attrs_define(repr=False)
class InviteLinkRedeem:
    """
    Attributes:
        token (None | str | Omit):
    """

    token: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        token: str | Omit | None
        if isinstance(self.token, Omit):
            token = OMIT
        else:
            token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if token is not OMIT:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        token = _parse_token(d.pop("token", OMIT))

        invite_link_redeem = cls(
            token=token,
        )

        return invite_link_redeem
