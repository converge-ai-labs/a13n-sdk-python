from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.filesystem_inventory_filesystems import FilesystemInventoryFilesystems


T = TypeVar("T", bound="FilesystemInventory")


@_attrs_define(repr=False)
class FilesystemInventory:
    """
    Attributes:
        truncated (bool):
        filesystems (FilesystemInventoryFilesystems | Omit):
    """

    truncated: bool
    filesystems: FilesystemInventoryFilesystems | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        truncated = self.truncated

        filesystems: dict[str, Any] | Omit = OMIT
        if not isinstance(self.filesystems, Omit):
            filesystems = self.filesystems.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "truncated": truncated,
            }
        )
        if filesystems is not OMIT:
            field_dict["filesystems"] = filesystems

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.filesystem_inventory_filesystems import FilesystemInventoryFilesystems

        d = dict(src_dict)
        truncated = d.pop("truncated")

        _filesystems = d.pop("filesystems", OMIT)
        filesystems: FilesystemInventoryFilesystems | Omit
        if isinstance(_filesystems, Omit):
            filesystems = OMIT
        else:
            filesystems = FilesystemInventoryFilesystems.from_dict(_filesystems)

        filesystem_inventory = cls(
            truncated=truncated,
            filesystems=filesystems,
        )

        filesystem_inventory.additional_properties = d
        return filesystem_inventory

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
