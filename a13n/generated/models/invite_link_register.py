from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="InviteLinkRegister")


@_attrs_define(repr=False)
class InviteLinkRegister:
    """
    Attributes:
        email (str):
        password (str):
        name (None | str | Omit):
        token (None | str | Omit):
    """

    email: str
    password: str
    name: str | Omit | None = OMIT
    token: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        password = self.password

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        token: str | Omit | None
        if isinstance(self.token, Omit):
            token = OMIT
        else:
            token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "password": password,
            }
        )
        if name is not OMIT:
            field_dict["name"] = name
        if token is not OMIT:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        password = d.pop("password")

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        token = _parse_token(d.pop("token", OMIT))

        invite_link_register = cls(
            email=email,
            password=password,
            name=name,
            token=token,
        )

        return invite_link_register
