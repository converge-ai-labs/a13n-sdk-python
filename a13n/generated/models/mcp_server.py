from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.mcp_auth import McpAuth
from ..types import OMIT, Omit

T = TypeVar("T", bound="McpServer")


@_attrs_define(repr=False)
class McpServer:
    """
    Attributes:
        auth (McpAuth):
        description (str):
        key (str):
        name (str):
        url (str):
        documentation_url (None | str | Omit):
        header_names (list[str] | Omit):
        logo_url (None | str | Omit):
        requirements (str | Omit):
    """

    auth: McpAuth
    description: str
    key: str
    name: str
    url: str
    documentation_url: str | Omit | None = OMIT
    header_names: list[str] | Omit = OMIT
    logo_url: str | Omit | None = OMIT
    requirements: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        auth = self.auth.value

        description = self.description

        key = self.key

        name = self.name

        url = self.url

        documentation_url: str | Omit | None
        if isinstance(self.documentation_url, Omit):
            documentation_url = OMIT
        else:
            documentation_url = self.documentation_url

        header_names: list[str] | Omit = OMIT
        if not isinstance(self.header_names, Omit):
            header_names = self.header_names

        logo_url: str | Omit | None
        if isinstance(self.logo_url, Omit):
            logo_url = OMIT
        else:
            logo_url = self.logo_url

        requirements = self.requirements

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "auth": auth,
                "description": description,
                "key": key,
                "name": name,
                "url": url,
            }
        )
        if documentation_url is not OMIT:
            field_dict["documentation_url"] = documentation_url
        if header_names is not OMIT:
            field_dict["header_names"] = header_names
        if logo_url is not OMIT:
            field_dict["logo_url"] = logo_url
        if requirements is not OMIT:
            field_dict["requirements"] = requirements

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auth = McpAuth(d.pop("auth"))

        description = d.pop("description")

        key = d.pop("key")

        name = d.pop("name")

        url = d.pop("url")

        def _parse_documentation_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        documentation_url = _parse_documentation_url(d.pop("documentation_url", OMIT))

        header_names = cast(list[str], d.pop("header_names", OMIT))

        def _parse_logo_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        logo_url = _parse_logo_url(d.pop("logo_url", OMIT))

        requirements = d.pop("requirements", OMIT)

        mcp_server = cls(
            auth=auth,
            description=description,
            key=key,
            name=name,
            url=url,
            documentation_url=documentation_url,
            header_names=header_names,
            logo_url=logo_url,
            requirements=requirements,
        )

        return mcp_server
