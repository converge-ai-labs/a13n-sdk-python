from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ServiceAccountCreate")


@_attrs_define(repr=False)
class ServiceAccountCreate:
    """
    Attributes:
        name (str):
        description (str | Omit):
        role (str | Omit):
    """

    name: str
    description: str | Omit = OMIT
    role: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        role = self.role

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if role is not OMIT:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", OMIT)

        role = d.pop("role", OMIT)

        service_account_create = cls(
            name=name,
            description=description,
            role=role,
        )

        return service_account_create
