from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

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

    def to_dict(self) -> dict[str, Any]:
        truncated = self.truncated

        filesystems: dict[str, Any] | Omit = OMIT
        if not isinstance(self.filesystems, Omit):
            filesystems = self.filesystems.to_dict()

        field_dict: dict[str, Any] = {}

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

        return filesystem_inventory
