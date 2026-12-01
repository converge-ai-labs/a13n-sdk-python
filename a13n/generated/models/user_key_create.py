from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="UserKeyCreate")


@_attrs_define(repr=False)
class UserKeyCreate:
    """
    Attributes:
        name (str):
        workspace_id (str):
        expires_at (datetime.datetime | None | Omit):
    """

    name: str
    workspace_id: str
    expires_at: datetime.datetime | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        workspace_id = self.workspace_id

        expires_at: str | Omit | None
        if isinstance(self.expires_at, Omit):
            expires_at = OMIT
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "workspace_id": workspace_id,
            }
        )
        if expires_at is not OMIT:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        workspace_id = d.pop("workspace_id")

        def _parse_expires_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at", OMIT))

        user_key_create = cls(
            name=name,
            workspace_id=workspace_id,
            expires_at=expires_at,
        )

        return user_key_create
