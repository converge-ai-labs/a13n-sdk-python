from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ExternalSecretRef")


@_attrs_define(repr=False)
class ExternalSecretRef:
    """
    Attributes:
        key (str):
        store_id (str):
        field (None | str | Omit):
        version (int | None | str | Omit):
    """

    key: str
    store_id: str
    field: str | Omit | None = OMIT
    version: int | str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        store_id = self.store_id

        field: str | Omit | None
        if isinstance(self.field, Omit):
            field = OMIT
        else:
            field = self.field

        version: int | str | Omit | None
        if isinstance(self.version, Omit):
            version = OMIT
        else:
            version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "store_id": store_id,
            }
        )
        if field is not OMIT:
            field_dict["field"] = field
        if version is not OMIT:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        store_id = d.pop("store_id")

        def _parse_field(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        field = _parse_field(d.pop("field", OMIT))

        def _parse_version(data: object) -> int | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "eb6cf91c5bb9")
            if branch == 0:
                return cast(int, data)
            if branch == 1:
                return cast(str, data)
            raise ValueError("Value does not match its Service union branch")

        version = _parse_version(d.pop("version", OMIT))

        external_secret_ref = cls(
            key=key,
            store_id=store_id,
            field=field,
            version=version,
        )

        return external_secret_ref
