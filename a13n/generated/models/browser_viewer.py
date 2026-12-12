from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.browser_viewer_protocol import BrowserViewerProtocol
from ..types import OMIT, Omit

T = TypeVar("T", bound="BrowserViewer")


@_attrs_define(repr=False)
class BrowserViewer:
    """Sensitive, authorized control response; excluded from ordinary Browser reads.

    Attributes:
        episode (int):
        expires_at (datetime.datetime):
        url (str):
        generation (int | None | Omit):
        password (None | str | Omit):
        protocol (BrowserViewerProtocol | Omit):
        token (None | str | Omit):
    """

    episode: int
    expires_at: datetime.datetime
    url: str
    generation: int | Omit | None = OMIT
    password: str | Omit | None = OMIT
    protocol: BrowserViewerProtocol | Omit = OMIT
    token: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        episode = self.episode

        expires_at = self.expires_at.isoformat()

        url = self.url

        generation: int | Omit | None
        if isinstance(self.generation, Omit):
            generation = OMIT
        else:
            generation = self.generation

        password: str | Omit | None
        if isinstance(self.password, Omit):
            password = OMIT
        else:
            password = self.password

        protocol: str | Omit = OMIT
        if not isinstance(self.protocol, Omit):
            protocol = self.protocol.value

        token: str | Omit | None
        if isinstance(self.token, Omit):
            token = OMIT
        else:
            token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "episode": episode,
                "expires_at": expires_at,
                "url": url,
            }
        )
        if generation is not OMIT:
            field_dict["generation"] = generation
        if password is not OMIT:
            field_dict["password"] = password
        if protocol is not OMIT:
            field_dict["protocol"] = protocol
        if token is not OMIT:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        episode = d.pop("episode")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        url = d.pop("url")

        def _parse_generation(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        generation = _parse_generation(d.pop("generation", OMIT))

        def _parse_password(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        password = _parse_password(d.pop("password", OMIT))

        _protocol = d.pop("protocol", OMIT)
        protocol: BrowserViewerProtocol | Omit
        if isinstance(_protocol, Omit):
            protocol = OMIT
        else:
            protocol = BrowserViewerProtocol(_protocol)

        def _parse_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        token = _parse_token(d.pop("token", OMIT))

        browser_viewer = cls(
            episode=episode,
            expires_at=expires_at,
            url=url,
            generation=generation,
            password=password,
            protocol=protocol,
            token=token,
        )

        browser_viewer.additional_properties = d
        return browser_viewer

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
