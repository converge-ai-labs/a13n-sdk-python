from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="VercelOptionsRequest")


@_attrs_define(repr=False)
class VercelOptionsRequest:
    """
    Attributes:
        api_key (str):
        cursor (int | None | Omit):
        team_id (None | str | Omit):
    """

    api_key: str
    cursor: int | Omit | None = OMIT
    team_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        cursor: int | Omit | None
        if isinstance(self.cursor, Omit):
            cursor = OMIT
        else:
            cursor = self.cursor

        team_id: str | Omit | None
        if isinstance(self.team_id, Omit):
            team_id = OMIT
        else:
            team_id = self.team_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_key": api_key,
            }
        )
        if cursor is not OMIT:
            field_dict["cursor"] = cursor
        if team_id is not OMIT:
            field_dict["team_id"] = team_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("api_key")

        def _parse_cursor(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        cursor = _parse_cursor(d.pop("cursor", OMIT))

        def _parse_team_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        team_id = _parse_team_id(d.pop("team_id", OMIT))

        vercel_options_request = cls(
            api_key=api_key,
            cursor=cursor,
            team_id=team_id,
        )

        return vercel_options_request
