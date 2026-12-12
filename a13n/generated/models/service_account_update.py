from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.service_account_update_status import ServiceAccountUpdateStatus
from ..types import OMIT, Omit

T = TypeVar("T", bound="ServiceAccountUpdate")


@_attrs_define(repr=False)
class ServiceAccountUpdate:
    """
    Attributes:
        description (None | str | Omit):
        name (str | Omit):
        role (str | Omit):
        status (ServiceAccountUpdateStatus | Omit):
    """

    description: str | Omit | None = OMIT
    name: str | Omit = OMIT
    role: str | Omit = OMIT
    status: ServiceAccountUpdateStatus | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        name = self.name

        role = self.role

        status: str | Omit = OMIT
        if not isinstance(self.status, Omit):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not OMIT:
            field_dict["description"] = description
        if name is not OMIT:
            field_dict["name"] = name
        if role is not OMIT:
            field_dict["role"] = role
        if status is not OMIT:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        name = d.pop("name", OMIT)

        role = d.pop("role", OMIT)

        _status = d.pop("status", OMIT)
        status: ServiceAccountUpdateStatus | Omit
        if isinstance(_status, Omit):
            status = OMIT
        else:
            status = ServiceAccountUpdateStatus(_status)

        service_account_update = cls(
            description=description,
            name=name,
            role=role,
            status=status,
        )

        return service_account_update
