from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ProfileUpdate")


@_attrs_define(repr=False)
class ProfileUpdate:
    """
    Attributes:
        current_password (str | Omit):
        email (str | Omit):
        name (str | Omit):
    """

    current_password: str | Omit = OMIT
    email: str | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        current_password = self.current_password

        email = self.email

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
        current_password = d.pop("current_password", OMIT)

        email = d.pop("email", OMIT)

        name = d.pop("name", OMIT)

        profile_update = cls(
            current_password=current_password,
            email=email,
            name=name,
        )

        return profile_update
