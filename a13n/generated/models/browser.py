from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.browser_provider_availability import BrowserProviderAvailability
from ..models.browser_source import BrowserSource
from ..models.browser_status import BrowserStatus
from ..models.control_status import ControlStatus
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.browser_size import BrowserSize


T = TypeVar("T", bound="Browser")


@_attrs_define(repr=False)
class Browser:
    """
    Attributes:
        control (ControlStatus):
        control_expires_at (datetime.datetime | None):
        created_at (datetime.datetime):
        delete_after_seconds (int | None):
        episode (int):
        expires_at (datetime.datetime | None):
        failure (None | str):
        generation (int):
        id (str):
        idle_seconds (int | None):
        name (str):
        organization_id (str):
        provider_id (None | str):
        source (BrowserSource):
        status (BrowserStatus):
        stop_after_seconds (int | None):
        updated_at (datetime.datetime):
        version (int):
        workspace_id (str):
        app_id (None | str | Omit):
        desktop_resize_available (bool | Omit):
        display_size (BrowserSize | None | Omit):
        geometry_revision (int | Omit):
        provider_availability (BrowserProviderAvailability | Omit):
        supports_stop (bool | Omit):
        supports_viewer (bool | Omit):
    """

    control: ControlStatus
    control_expires_at: datetime.datetime | None
    created_at: datetime.datetime
    delete_after_seconds: int | None
    episode: int
    expires_at: datetime.datetime | None
    failure: str | None
    generation: int
    id: str
    idle_seconds: int | None
    name: str
    organization_id: str
    provider_id: str | None
    source: BrowserSource
    status: BrowserStatus
    stop_after_seconds: int | None
    updated_at: datetime.datetime
    version: int
    workspace_id: str
    app_id: str | Omit | None = OMIT
    desktop_resize_available: bool | Omit = OMIT
    display_size: BrowserSize | Omit | None = OMIT
    geometry_revision: int | Omit = OMIT
    provider_availability: BrowserProviderAvailability | Omit = OMIT
    supports_stop: bool | Omit = OMIT
    supports_viewer: bool | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.browser_size import BrowserSize

        control = self.control.value

        control_expires_at: str | None
        if isinstance(self.control_expires_at, datetime.datetime):
            control_expires_at = self.control_expires_at.isoformat()
        else:
            control_expires_at = self.control_expires_at

        created_at = self.created_at.isoformat()

        delete_after_seconds: int | None
        delete_after_seconds = self.delete_after_seconds

        episode = self.episode

        expires_at: str | None
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        failure: str | None
        failure = self.failure

        generation = self.generation

        id = self.id

        idle_seconds: int | None
        idle_seconds = self.idle_seconds

        name = self.name

        organization_id = self.organization_id

        provider_id: str | None
        provider_id = self.provider_id

        source = self.source.value

        status = self.status.value

        stop_after_seconds: int | None
        stop_after_seconds = self.stop_after_seconds

        updated_at = self.updated_at.isoformat()

        version = self.version

        workspace_id = self.workspace_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        desktop_resize_available = self.desktop_resize_available

        display_size: dict[str, Any] | Omit | None
        if isinstance(self.display_size, Omit):
            display_size = OMIT
        elif isinstance(self.display_size, BrowserSize):
            display_size = self.display_size.to_dict()
        else:
            display_size = self.display_size

        geometry_revision = self.geometry_revision

        provider_availability: str | Omit = OMIT
        if not isinstance(self.provider_availability, Omit):
            provider_availability = self.provider_availability.value

        supports_stop = self.supports_stop

        supports_viewer = self.supports_viewer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "control": control,
                "control_expires_at": control_expires_at,
                "created_at": created_at,
                "delete_after_seconds": delete_after_seconds,
                "episode": episode,
                "expires_at": expires_at,
                "failure": failure,
                "generation": generation,
                "id": id,
                "idle_seconds": idle_seconds,
                "name": name,
                "organization_id": organization_id,
                "provider_id": provider_id,
                "source": source,
                "status": status,
                "stop_after_seconds": stop_after_seconds,
                "updated_at": updated_at,
                "version": version,
                "workspace_id": workspace_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if desktop_resize_available is not OMIT:
            field_dict["desktop_resize_available"] = desktop_resize_available
        if display_size is not OMIT:
            field_dict["display_size"] = display_size
        if geometry_revision is not OMIT:
            field_dict["geometry_revision"] = geometry_revision
        if provider_availability is not OMIT:
            field_dict["provider_availability"] = provider_availability
        if supports_stop is not OMIT:
            field_dict["supports_stop"] = supports_stop
        if supports_viewer is not OMIT:
            field_dict["supports_viewer"] = supports_viewer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser_size import BrowserSize

        d = dict(src_dict)
        control = ControlStatus(d.pop("control"))

        def _parse_control_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            control_expires_at_type_0 = datetime.datetime.fromisoformat(data)

            return control_expires_at_type_0

        control_expires_at = _parse_control_expires_at(d.pop("control_expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_delete_after_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        delete_after_seconds = _parse_delete_after_seconds(d.pop("delete_after_seconds"))

        episode = d.pop("episode")

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            expires_at_type_0 = datetime.datetime.fromisoformat(data)

            return expires_at_type_0

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_failure(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        failure = _parse_failure(d.pop("failure"))

        generation = d.pop("generation")

        id = d.pop("id")

        def _parse_idle_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        idle_seconds = _parse_idle_seconds(d.pop("idle_seconds"))

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        def _parse_provider_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        provider_id = _parse_provider_id(d.pop("provider_id"))

        source = BrowserSource(d.pop("source"))

        status = BrowserStatus(d.pop("status"))

        def _parse_stop_after_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        stop_after_seconds = _parse_stop_after_seconds(d.pop("stop_after_seconds"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        workspace_id = d.pop("workspace_id")

        def _parse_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        app_id = _parse_app_id(d.pop("app_id", OMIT))

        desktop_resize_available = d.pop("desktop_resize_available", OMIT)

        def _parse_display_size(data: object) -> BrowserSize | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            display_size_type_0 = BrowserSize.from_dict(data)

            return display_size_type_0

        display_size = _parse_display_size(d.pop("display_size", OMIT))

        geometry_revision = d.pop("geometry_revision", OMIT)

        _provider_availability = d.pop("provider_availability", OMIT)
        provider_availability: BrowserProviderAvailability | Omit
        if isinstance(_provider_availability, Omit):
            provider_availability = OMIT
        else:
            provider_availability = BrowserProviderAvailability(_provider_availability)

        supports_stop = d.pop("supports_stop", OMIT)

        supports_viewer = d.pop("supports_viewer", OMIT)

        browser = cls(
            control=control,
            control_expires_at=control_expires_at,
            created_at=created_at,
            delete_after_seconds=delete_after_seconds,
            episode=episode,
            expires_at=expires_at,
            failure=failure,
            generation=generation,
            id=id,
            idle_seconds=idle_seconds,
            name=name,
            organization_id=organization_id,
            provider_id=provider_id,
            source=source,
            status=status,
            stop_after_seconds=stop_after_seconds,
            updated_at=updated_at,
            version=version,
            workspace_id=workspace_id,
            app_id=app_id,
            desktop_resize_available=desktop_resize_available,
            display_size=display_size,
            geometry_revision=geometry_revision,
            provider_availability=provider_availability,
            supports_stop=supports_stop,
            supports_viewer=supports_viewer,
        )

        browser.additional_properties = d
        return browser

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
