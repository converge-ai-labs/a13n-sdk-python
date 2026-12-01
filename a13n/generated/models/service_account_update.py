from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.service_account_update_status_type_0 import ServiceAccountUpdateStatusType0
from ..types import OMIT, Omit

T = TypeVar("T", bound="ServiceAccountUpdate")


@_attrs_define(repr=False)
class ServiceAccountUpdate:
    """
    Attributes:
        description (None | str | Omit):
        name (None | str | Omit):
        role (None | str | Omit):
        status (None | ServiceAccountUpdateStatusType0 | Omit):
    """

    description: str | Omit | None = OMIT
    name: str | Omit | None = OMIT
    role: str | Omit | None = OMIT
    status: ServiceAccountUpdateStatusType0 | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        role: str | Omit | None
        if isinstance(self.role, Omit):
            role = OMIT
        else:
            role = self.role

        status: str | Omit | None
        if isinstance(self.status, Omit):
            status = OMIT
        elif isinstance(self.status, ServiceAccountUpdateStatusType0):
            status = self.status.value
        else:
            status = self.status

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

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_role(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        role = _parse_role(d.pop("role", OMIT))

        def _parse_status(data: object) -> ServiceAccountUpdateStatusType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = ServiceAccountUpdateStatusType0(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ServiceAccountUpdateStatusType0 | Omit | None, data)

        status = _parse_status(d.pop("status", OMIT))

        service_account_update = cls(
            description=description,
            name=name,
            role=role,
            status=status,
        )

        return service_account_update
