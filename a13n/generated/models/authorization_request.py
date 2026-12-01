from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AuthorizationRequest")


@_attrs_define(repr=False)
class AuthorizationRequest:
    """
    Attributes:
        return_url (None | str | Omit):
    """

    return_url: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        return_url: str | Omit | None
        if isinstance(self.return_url, Omit):
            return_url = OMIT
        else:
            return_url = self.return_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if return_url is not OMIT:
            field_dict["return_url"] = return_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_return_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        return_url = _parse_return_url(d.pop("return_url", OMIT))

        authorization_request = cls(
            return_url=return_url,
        )

        return authorization_request
