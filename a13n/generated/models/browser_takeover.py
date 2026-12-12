from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="BrowserTakeover")


@_attrs_define(repr=False)
class BrowserTakeover:
    """
    Attributes:
        lease_seconds (int | None | Omit):
        thread_id (None | str | Omit):
    """

    lease_seconds: int | Omit | None = OMIT
    thread_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        lease_seconds: int | Omit | None
        if isinstance(self.lease_seconds, Omit):
            lease_seconds = OMIT
        else:
            lease_seconds = self.lease_seconds

        thread_id: str | Omit | None
        if isinstance(self.thread_id, Omit):
            thread_id = OMIT
        else:
            thread_id = self.thread_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if lease_seconds is not OMIT:
            field_dict["lease_seconds"] = lease_seconds
        if thread_id is not OMIT:
            field_dict["thread_id"] = thread_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_lease_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        lease_seconds = _parse_lease_seconds(d.pop("lease_seconds", OMIT))

        def _parse_thread_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        thread_id = _parse_thread_id(d.pop("thread_id", OMIT))

        browser_takeover = cls(
            lease_seconds=lease_seconds,
            thread_id=thread_id,
        )

        return browser_takeover
