from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="InvitationAccept")


@_attrs_define(repr=False)
class InvitationAccept:
    """
    Attributes:
        password (str):
        token (str):
        name (None | str | Omit):
    """

    password: str
    token: str
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        password = self.password

        token = self.token

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "password": password,
                "token": token,
            }
        )
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        password = d.pop("password")

        token = d.pop("token")

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        invitation_accept = cls(
            password=password,
            token=token,
            name=name,
        )

        return invitation_accept
