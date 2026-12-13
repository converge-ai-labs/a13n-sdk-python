from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_availability import ProviderAvailability
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.provider_config import ProviderConfig


T = TypeVar("T", bound="Provider")


@_attrs_define(repr=False)
class Provider:
    """
    Attributes:
        config (ProviderConfig):
        created_at (datetime.datetime):
        created_by_id (None | str):
        credential_configured (bool):
        enabled (bool):
        header_names (list[str]):
        id (str):
        name (str):
        organization_id (str):
        type_ (str):
        updated_at (datetime.datetime):
        updated_by_id (None | str):
        version (int):
        workspace_id (str):
        availability (ProviderAvailability | Omit):
        managed_deployment (bool | Omit):
        owner_app_id (None | str | Omit):
    """

    config: ProviderConfig
    created_at: datetime.datetime
    created_by_id: str | None
    credential_configured: bool
    enabled: bool
    header_names: list[str]
    id: str
    name: str
    organization_id: str
    type_: str
    updated_at: datetime.datetime
    updated_by_id: str | None
    version: int
    workspace_id: str
    availability: ProviderAvailability | Omit = OMIT
    managed_deployment: bool | Omit = OMIT
    owner_app_id: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        created_at = self.created_at.isoformat()

        created_by_id: str | None
        created_by_id = self.created_by_id

        credential_configured = self.credential_configured

        enabled = self.enabled

        header_names = self.header_names

        id = self.id

        name = self.name

        organization_id = self.organization_id

        type_ = self.type_

        updated_at = self.updated_at.isoformat()

        updated_by_id: str | None
        updated_by_id = self.updated_by_id

        version = self.version

        workspace_id = self.workspace_id

        availability: str | Omit = OMIT
        if not isinstance(self.availability, Omit):
            availability = self.availability.value

        managed_deployment = self.managed_deployment

        owner_app_id: str | Omit | None
        if isinstance(self.owner_app_id, Omit):
            owner_app_id = OMIT
        else:
            owner_app_id = self.owner_app_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "created_at": created_at,
                "created_by_id": created_by_id,
                "credential_configured": credential_configured,
                "enabled": enabled,
                "header_names": header_names,
                "id": id,
                "name": name,
                "organization_id": organization_id,
                "type": type_,
                "updated_at": updated_at,
                "updated_by_id": updated_by_id,
                "version": version,
                "workspace_id": workspace_id,
            }
        )
        if availability is not OMIT:
            field_dict["availability"] = availability
        if managed_deployment is not OMIT:
            field_dict["managed_deployment"] = managed_deployment
        if owner_app_id is not OMIT:
            field_dict["owner_app_id"] = owner_app_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_config import ProviderConfig

        d = dict(src_dict)
        config = ProviderConfig.from_dict(d.pop("config"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_created_by_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        created_by_id = _parse_created_by_id(d.pop("created_by_id"))

        credential_configured = d.pop("credential_configured")

        enabled = d.pop("enabled")

        header_names = cast(list[str], d.pop("header_names"))

        id = d.pop("id")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        type_ = d.pop("type")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_updated_by_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        updated_by_id = _parse_updated_by_id(d.pop("updated_by_id"))

        version = d.pop("version")

        workspace_id = d.pop("workspace_id")

        _availability = d.pop("availability", OMIT)
        availability: ProviderAvailability | Omit
        if isinstance(_availability, Omit):
            availability = OMIT
        else:
            availability = ProviderAvailability(_availability)

        managed_deployment = d.pop("managed_deployment", OMIT)

        def _parse_owner_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        owner_app_id = _parse_owner_app_id(d.pop("owner_app_id", OMIT))

        provider = cls(
            config=config,
            created_at=created_at,
            created_by_id=created_by_id,
            credential_configured=credential_configured,
            enabled=enabled,
            header_names=header_names,
            id=id,
            name=name,
            organization_id=organization_id,
            type_=type_,
            updated_at=updated_at,
            updated_by_id=updated_by_id,
            version=version,
            workspace_id=workspace_id,
            availability=availability,
            managed_deployment=managed_deployment,
            owner_app_id=owner_app_id,
        )

        provider.additional_properties = d
        return provider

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
