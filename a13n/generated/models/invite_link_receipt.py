from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.invite_link import InviteLink


T = TypeVar("T", bound="InviteLinkReceipt")


@_attrs_define(repr=False)
class InviteLinkReceipt:
    """
    Attributes:
        invite_link (InviteLink):
        invite_url (str):
    """

    invite_link: InviteLink
    invite_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invite_link = self.invite_link.to_dict()

        invite_url = self.invite_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invite_link": invite_link,
                "invite_url": invite_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invite_link import InviteLink

        d = dict(src_dict)
        invite_link = InviteLink.from_dict(d.pop("invite_link"))

        invite_url = d.pop("invite_url")

        invite_link_receipt = cls(
            invite_link=invite_link,
            invite_url=invite_url,
        )

        invite_link_receipt.additional_properties = d
        return invite_link_receipt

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
