from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="IceServer")


@_attrs_define(repr=False)
class IceServer:
    """
    Attributes:
        urls (list[str] | str):
        credential (None | str | Omit):
        username (None | str | Omit):
    """

    urls: list[str] | str
    credential: str | Omit | None = OMIT
    username: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        urls: list[str] | str
        if isinstance(self.urls, list):
            urls = self.urls

        else:
            urls = self.urls

        credential: str | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        else:
            credential = self.credential

        username: str | Omit | None
        if isinstance(self.username, Omit):
            username = OMIT
        else:
            username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "urls": urls,
            }
        )
        if credential is not OMIT:
            field_dict["credential"] = credential
        if username is not OMIT:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_urls(data: object) -> list[str] | str:
            from a13n._union import choose_union

            branch = choose_union(data, "fbee1be1d415")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                if not isinstance(data, list):
                    raise ValueError("Value does not match its Service union branch")
                urls_type_1 = cast(list[str], data)

                return urls_type_1
            raise ValueError("Value does not match its Service union branch")

        urls = _parse_urls(d.pop("urls"))

        def _parse_credential(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        credential = _parse_credential(d.pop("credential", OMIT))

        def _parse_username(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        username = _parse_username(d.pop("username", OMIT))

        ice_server = cls(
            urls=urls,
            credential=credential,
            username=username,
        )

        ice_server.additional_properties = d
        return ice_server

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
