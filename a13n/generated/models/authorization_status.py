from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.authorization_status_state import AuthorizationStatusState
from ..types import OMIT, Omit

T = TypeVar("T", bound="AuthorizationStatus")


@_attrs_define(repr=False)
class AuthorizationStatus:
    """
    Attributes:
        provider_id (str):
        state (AuthorizationStatusState):
        client_id (None | str | Omit):
        email (None | str | Omit):
        expires_at (datetime.datetime | None | Omit):
        message (None | str | Omit):
        pending (bool | Omit):
        subject (None | str | Omit):
    """

    provider_id: str
    state: AuthorizationStatusState
    client_id: str | Omit | None = OMIT
    email: str | Omit | None = OMIT
    expires_at: datetime.datetime | Omit | None = OMIT
    message: str | Omit | None = OMIT
    pending: bool | Omit = OMIT
    subject: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_id = self.provider_id

        state = self.state.value

        client_id: str | Omit | None
        if isinstance(self.client_id, Omit):
            client_id = OMIT
        else:
            client_id = self.client_id

        email: str | Omit | None
        if isinstance(self.email, Omit):
            email = OMIT
        else:
            email = self.email

        expires_at: str | Omit | None
        if isinstance(self.expires_at, Omit):
            expires_at = OMIT
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        message: str | Omit | None
        if isinstance(self.message, Omit):
            message = OMIT
        else:
            message = self.message

        pending = self.pending

        subject: str | Omit | None
        if isinstance(self.subject, Omit):
            subject = OMIT
        else:
            subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider_id": provider_id,
                "state": state,
            }
        )
        if client_id is not OMIT:
            field_dict["client_id"] = client_id
        if email is not OMIT:
            field_dict["email"] = email
        if expires_at is not OMIT:
            field_dict["expires_at"] = expires_at
        if message is not OMIT:
            field_dict["message"] = message
        if pending is not OMIT:
            field_dict["pending"] = pending
        if subject is not OMIT:
            field_dict["subject"] = subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider_id = d.pop("provider_id")

        state = AuthorizationStatusState(d.pop("state"))

        def _parse_client_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        client_id = _parse_client_id(d.pop("client_id", OMIT))

        def _parse_email(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        email = _parse_email(d.pop("email", OMIT))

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

        def _parse_message(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        message = _parse_message(d.pop("message", OMIT))

        pending = d.pop("pending", OMIT)

        def _parse_subject(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        subject = _parse_subject(d.pop("subject", OMIT))

        authorization_status = cls(
            provider_id=provider_id,
            state=state,
            client_id=client_id,
            email=email,
            expires_at=expires_at,
            message=message,
            pending=pending,
            subject=subject,
        )

        authorization_status.additional_properties = d
        return authorization_status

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
