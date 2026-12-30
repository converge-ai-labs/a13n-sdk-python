from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.secret_store_config import SecretStoreConfig


T = TypeVar("T", bound="SecretStore")


@_attrs_define(repr=False)
class SecretStore:
    """
    Attributes:
        config (SecretStoreConfig):
        created_at (datetime.datetime):
        created_by_id (str):
        description (str):
        enabled (bool):
        id (str):
        name (str):
        organization_id (str):
        profile (None | str):
        type_ (str):
        updated_at (datetime.datetime):
        updated_by_id (str):
        version (int):
        workspace_id (str):
    """

    config: SecretStoreConfig
    created_at: datetime.datetime
    created_by_id: str
    description: str
    enabled: bool
    id: str
    name: str
    organization_id: str
    profile: str | None
    type_: str
    updated_at: datetime.datetime
    updated_by_id: str
    version: int
    workspace_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        created_at = self.created_at.isoformat()

        created_by_id = self.created_by_id

        description = self.description

        enabled = self.enabled

        id = self.id

        name = self.name

        organization_id = self.organization_id

        profile: str | None
        profile = self.profile

        type_ = self.type_

        updated_at = self.updated_at.isoformat()

        updated_by_id = self.updated_by_id

        version = self.version

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "created_at": created_at,
                "created_by_id": created_by_id,
                "description": description,
                "enabled": enabled,
                "id": id,
                "name": name,
                "organization_id": organization_id,
                "profile": profile,
                "type": type_,
                "updated_at": updated_at,
                "updated_by_id": updated_by_id,
                "version": version,
                "workspace_id": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.secret_store_config import SecretStoreConfig

        d = dict(src_dict)
        config = SecretStoreConfig.from_dict(d.pop("config"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_id = d.pop("created_by_id")

        description = d.pop("description")

        enabled = d.pop("enabled")

        id = d.pop("id")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        def _parse_profile(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        profile = _parse_profile(d.pop("profile"))

        type_ = d.pop("type")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        updated_by_id = d.pop("updated_by_id")

        version = d.pop("version")

        workspace_id = d.pop("workspace_id")

        secret_store = cls(
            config=config,
            created_at=created_at,
            created_by_id=created_by_id,
            description=description,
            enabled=enabled,
            id=id,
            name=name,
            organization_id=organization_id,
            profile=profile,
            type_=type_,
            updated_at=updated_at,
            updated_by_id=updated_by_id,
            version=version,
            workspace_id=workspace_id,
        )

        secret_store.additional_properties = d
        return secret_store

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

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
