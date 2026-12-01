from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ProfileUpdate")


@_attrs_define(repr=False)
class ProfileUpdate:
    """
    Attributes:
        current_password (None | str | Omit):
        email (None | str | Omit):
        name (None | str | Omit):
    """

    current_password: str | Omit | None = OMIT
    email: str | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        current_password: str | Omit | None
        if isinstance(self.current_password, Omit):
            current_password = OMIT
        else:
            current_password = self.current_password

        email: str | Omit | None
        if isinstance(self.email, Omit):
            email = OMIT
        else:
            email = self.email

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if current_password is not OMIT:
            field_dict["current_password"] = current_password
        if email is not OMIT:
            field_dict["email"] = email
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_current_password(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        current_password = _parse_current_password(d.pop("current_password", OMIT))

        def _parse_email(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        email = _parse_email(d.pop("email", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        profile_update = cls(
            current_password=current_password,
            email=email,
            name=name,
        )

        return profile_update
