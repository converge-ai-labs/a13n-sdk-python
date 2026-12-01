from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="EnvironmentUpdate")


@_attrs_define(repr=False)
class EnvironmentUpdate:
    """Fields left out stay unchanged. Only an external target has an endpoint and token; a new endpoint comes with
    its token, so a stored token never reaches an endpoint it was not entered for.

        Attributes:
            endpoint (None | str | Omit):
            name (None | str | Omit):
            token (None | str | Omit):
    """

    endpoint: str | Omit | None = OMIT
    name: str | Omit | None = OMIT
    token: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        endpoint: str | Omit | None
        if isinstance(self.endpoint, Omit):
            endpoint = OMIT
        else:
            endpoint = self.endpoint

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        token: str | Omit | None
        if isinstance(self.token, Omit):
            token = OMIT
        else:
            token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if endpoint is not OMIT:
            field_dict["endpoint"] = endpoint
        if name is not OMIT:
            field_dict["name"] = name
        if token is not OMIT:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_endpoint(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        endpoint = _parse_endpoint(d.pop("endpoint", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        token = _parse_token(d.pop("token", OMIT))

        environment_update = cls(
            endpoint=endpoint,
            name=name,
            token=token,
        )

        return environment_update
