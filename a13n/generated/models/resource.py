from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.resource_disposition import ResourceDisposition
from ..models.resource_kind import ResourceKind
from ..types import OMIT, Omit

T = TypeVar("T", bound="Resource")


@_attrs_define(repr=False)
class Resource:
    """
    Attributes:
        kind (ResourceKind):
        name (str):
        disposition (ResourceDisposition | Omit):
        sub_paths (list[str] | Omit):
        uid (None | str | Omit):
    """

    kind: ResourceKind
    name: str
    disposition: ResourceDisposition | Omit = OMIT
    sub_paths: list[str] | Omit = OMIT
    uid: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        disposition: str | Omit = OMIT
        if not isinstance(self.disposition, Omit):
            disposition = self.disposition.value

        sub_paths: list[str] | Omit = OMIT
        if not isinstance(self.sub_paths, Omit):
            sub_paths = self.sub_paths

        uid: str | Omit | None
        if isinstance(self.uid, Omit):
            uid = OMIT
        else:
            uid = self.uid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
            }
        )
        if disposition is not OMIT:
            field_dict["disposition"] = disposition
        if sub_paths is not OMIT:
            field_dict["sub_paths"] = sub_paths
        if uid is not OMIT:
            field_dict["uid"] = uid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ResourceKind(d.pop("kind"))

        name = d.pop("name")

        _disposition = d.pop("disposition", OMIT)
        disposition: ResourceDisposition | Omit
        if isinstance(_disposition, Omit):
            disposition = OMIT
        else:
            disposition = ResourceDisposition(_disposition)

        sub_paths = cast(list[str], d.pop("sub_paths", OMIT))

        def _parse_uid(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        uid = _parse_uid(d.pop("uid", OMIT))

        resource = cls(
            kind=kind,
            name=name,
            disposition=disposition,
            sub_paths=sub_paths,
            uid=uid,
        )

        return resource
