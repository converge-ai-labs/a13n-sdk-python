from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="Event")


@_attrs_define(repr=False)
class Event:
    """
    Attributes:
        resource_uid (str):
        count (int | None | Omit):
        first_timestamp (None | str | Omit):
        last_timestamp (None | str | Omit):
        message (None | str | Omit):
        reason (None | str | Omit):
        type_ (None | str | Omit):
    """

    resource_uid: str
    count: int | Omit | None = OMIT
    first_timestamp: str | Omit | None = OMIT
    last_timestamp: str | Omit | None = OMIT
    message: str | Omit | None = OMIT
    reason: str | Omit | None = OMIT
    type_: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uid = self.resource_uid

        count: int | Omit | None
        if isinstance(self.count, Omit):
            count = OMIT
        else:
            count = self.count

        first_timestamp: str | Omit | None
        if isinstance(self.first_timestamp, Omit):
            first_timestamp = OMIT
        else:
            first_timestamp = self.first_timestamp

        last_timestamp: str | Omit | None
        if isinstance(self.last_timestamp, Omit):
            last_timestamp = OMIT
        else:
            last_timestamp = self.last_timestamp

        message: str | Omit | None
        if isinstance(self.message, Omit):
            message = OMIT
        else:
            message = self.message

        reason: str | Omit | None
        if isinstance(self.reason, Omit):
            reason = OMIT
        else:
            reason = self.reason

        type_: str | Omit | None
        if isinstance(self.type_, Omit):
            type_ = OMIT
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uid": resource_uid,
            }
        )
        if count is not OMIT:
            field_dict["count"] = count
        if first_timestamp is not OMIT:
            field_dict["first_timestamp"] = first_timestamp
        if last_timestamp is not OMIT:
            field_dict["last_timestamp"] = last_timestamp
        if message is not OMIT:
            field_dict["message"] = message
        if reason is not OMIT:
            field_dict["reason"] = reason
        if type_ is not OMIT:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uid = d.pop("resource_uid")

        def _parse_count(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        count = _parse_count(d.pop("count", OMIT))

        def _parse_first_timestamp(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        first_timestamp = _parse_first_timestamp(d.pop("first_timestamp", OMIT))

        def _parse_last_timestamp(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        last_timestamp = _parse_last_timestamp(d.pop("last_timestamp", OMIT))

        def _parse_message(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        message = _parse_message(d.pop("message", OMIT))

        def _parse_reason(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        reason = _parse_reason(d.pop("reason", OMIT))

        def _parse_type_(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        type_ = _parse_type_(d.pop("type", OMIT))

        event = cls(
            resource_uid=resource_uid,
            count=count,
            first_timestamp=first_timestamp,
            last_timestamp=last_timestamp,
            message=message,
            reason=reason,
            type_=type_,
        )

        event.additional_properties = d
        return event

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
