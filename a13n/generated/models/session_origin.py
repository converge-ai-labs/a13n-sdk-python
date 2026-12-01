from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="SessionOrigin")


@_attrs_define(repr=False)
class SessionOrigin:
    """Caller-supplied display context, not execution provenance or an authorization boundary.

    Attributes:
        application (str):
        external_id (None | str | Omit):
        name (None | str | Omit):
    """

    application: str
    external_id: str | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        application = self.application

        external_id: str | Omit | None
        if isinstance(self.external_id, Omit):
            external_id = OMIT
        else:
            external_id = self.external_id

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "application": application,
            }
        )
        if external_id is not OMIT:
            field_dict["external_id"] = external_id
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        application = d.pop("application")

        def _parse_external_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        external_id = _parse_external_id(d.pop("external_id", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        session_origin = cls(
            application=application,
            external_id=external_id,
            name=name,
        )

        return session_origin
