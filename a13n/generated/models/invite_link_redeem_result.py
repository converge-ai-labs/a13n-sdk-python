from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_link_redeem_result_status import InviteLinkRedeemResultStatus

T = TypeVar("T", bound="InviteLinkRedeemResult")


@_attrs_define(repr=False)
class InviteLinkRedeemResult:
    """
    Attributes:
        organization_id (str):
        role (str):
        status (InviteLinkRedeemResultStatus):
        workspace_id (None | str):
    """

    organization_id: str
    role: str
    status: InviteLinkRedeemResultStatus
    workspace_id: str | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        role = self.role

        status = self.status.value

        workspace_id: str | None
        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization_id": organization_id,
                "role": role,
                "status": status,
                "workspace_id": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        organization_id = d.pop("organization_id")

        role = d.pop("role")

        status = InviteLinkRedeemResultStatus(d.pop("status"))

        def _parse_workspace_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        workspace_id = _parse_workspace_id(d.pop("workspace_id"))

        invite_link_redeem_result = cls(
            organization_id=organization_id,
            role=role,
            status=status,
            workspace_id=workspace_id,
        )

        invite_link_redeem_result.additional_properties = d
        return invite_link_redeem_result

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
