from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.sandbox_grant import SandboxGrant


T = TypeVar("T", bound="FilesystemSandbox")


@_attrs_define(repr=False)
class FilesystemSandbox:
    """
    Attributes:
        mode (Literal['filesystem']):
        grants (list[SandboxGrant] | Omit):
    """

    mode: Literal["filesystem"]
    grants: list[SandboxGrant] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        grants: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.grants, Omit):
            grants = []
            for grants_item_data in self.grants:
                grants_item = grants_item_data.to_dict()
                grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
            }
        )
        if grants is not OMIT:
            field_dict["grants"] = grants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_grant import SandboxGrant

        d = dict(src_dict)
        mode = d.pop("mode")
        if mode != "filesystem" or type(mode) is not str:
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["filesystem"], mode)

        _grants = d.pop("grants", OMIT)
        grants: list[SandboxGrant] | Omit = OMIT
        if _grants is not OMIT:
            grants = []
            for grants_item_data in _grants:
                grants_item = SandboxGrant.from_dict(grants_item_data)

                grants.append(grants_item)

        filesystem_sandbox = cls(
            mode=mode,
            grants=grants,
        )

        return filesystem_sandbox
