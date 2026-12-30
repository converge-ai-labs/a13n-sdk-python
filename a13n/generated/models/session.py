from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.private_network_access import PrivateNetworkAccess
from ..models.session_purpose import SessionPurpose
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.session_labels import SessionLabels
    from ..models.session_memory_settings import SessionMemorySettings
    from ..models.session_origin import SessionOrigin
    from ..models.session_preview import SessionPreview


T = TypeVar("T", bound="Session")


@_attrs_define(repr=False)
class Session:
    """
    Attributes:
        auto_recreate_lost_environment (bool):
        cost (None | str):
        created_at (datetime.datetime):
        created_by_id (str):
        id (str):
        labels (SessionLabels):
        last_run_id (None | str):
        run_count (int):
        unpriced_requests (int):
        updated_at (datetime.datetime):
        version (int):
        workspace_id (str):
        app_id (None | str | Omit):
        memory (SessionMemorySettings | Omit): Participation and complete Space selection; policy belongs to each
            Space.
        origin (None | SessionOrigin | Omit):
        preview (None | SessionPreview | Omit):
        purpose (SessionPurpose | Omit):
        schedule_id (None | str | Omit):
        title (None | str | Omit):
        private_network_access (None | PrivateNetworkAccess | Omit):
    """

    auto_recreate_lost_environment: bool
    cost: str | None
    created_at: datetime.datetime
    created_by_id: str
    id: str
    labels: SessionLabels
    last_run_id: str | None
    run_count: int
    unpriced_requests: int
    updated_at: datetime.datetime
    version: int
    workspace_id: str
    app_id: str | Omit | None = OMIT
    memory: SessionMemorySettings | Omit = OMIT
    origin: SessionOrigin | Omit | None = OMIT
    preview: SessionPreview | Omit | None = OMIT
    purpose: SessionPurpose | Omit = OMIT
    schedule_id: str | Omit | None = OMIT
    title: str | Omit | None = OMIT
    private_network_access: PrivateNetworkAccess | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.session_origin import SessionOrigin
        from ..models.session_preview import SessionPreview

        auto_recreate_lost_environment = self.auto_recreate_lost_environment

        cost: str | None
        cost = self.cost

        created_at = self.created_at.isoformat()

        created_by_id = self.created_by_id

        id = self.id

        labels = self.labels.to_dict()

        last_run_id: str | None
        last_run_id = self.last_run_id

        run_count = self.run_count

        unpriced_requests = self.unpriced_requests

        updated_at = self.updated_at.isoformat()

        version = self.version

        workspace_id = self.workspace_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        memory: dict[str, Any] | Omit = OMIT
        if not isinstance(self.memory, Omit):
            memory = self.memory.to_dict()

        origin: dict[str, Any] | Omit | None
        if isinstance(self.origin, Omit):
            origin = OMIT
        elif isinstance(self.origin, SessionOrigin):
            origin = self.origin.to_dict()
        else:
            origin = self.origin

        preview: dict[str, Any] | Omit | None
        if isinstance(self.preview, Omit):
            preview = OMIT
        elif isinstance(self.preview, SessionPreview):
            preview = self.preview.to_dict()
        else:
            preview = self.preview

        purpose: str | Omit = OMIT
        if not isinstance(self.purpose, Omit):
            purpose = self.purpose.value

        schedule_id: str | Omit | None
        if isinstance(self.schedule_id, Omit):
            schedule_id = OMIT
        else:
            schedule_id = self.schedule_id

        title: str | Omit | None
        if isinstance(self.title, Omit):
            title = OMIT
        else:
            title = self.title

        private_network_access: str | Omit | None
        if isinstance(self.private_network_access, Omit):
            private_network_access = OMIT
        elif isinstance(self.private_network_access, PrivateNetworkAccess):
            private_network_access = self.private_network_access.value
        else:
            private_network_access = self.private_network_access

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "auto_recreate_lost_environment": auto_recreate_lost_environment,
                "cost": cost,
                "created_at": created_at,
                "created_by_id": created_by_id,
                "id": id,
                "labels": labels,
                "last_run_id": last_run_id,
                "run_count": run_count,
                "unpriced_requests": unpriced_requests,
                "updated_at": updated_at,
                "version": version,
                "workspace_id": workspace_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if memory is not OMIT:
            field_dict["memory"] = memory
        if origin is not OMIT:
            field_dict["origin"] = origin
        if preview is not OMIT:
            field_dict["preview"] = preview
        if purpose is not OMIT:
            field_dict["purpose"] = purpose
        if schedule_id is not OMIT:
            field_dict["schedule_id"] = schedule_id
        if title is not OMIT:
            field_dict["title"] = title
        if private_network_access is not OMIT:
            field_dict["private_network_access"] = private_network_access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_labels import SessionLabels
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.session_origin import SessionOrigin
        from ..models.session_preview import SessionPreview

        d = dict(src_dict)
        auto_recreate_lost_environment = d.pop("auto_recreate_lost_environment")

        def _parse_cost(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        cost = _parse_cost(d.pop("cost"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_id = d.pop("created_by_id")

        id = d.pop("id")

        labels = SessionLabels.from_dict(d.pop("labels"))

        def _parse_last_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        last_run_id = _parse_last_run_id(d.pop("last_run_id"))

        run_count = d.pop("run_count")

        unpriced_requests = d.pop("unpriced_requests")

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

        _memory = d.pop("memory", OMIT)
        memory: SessionMemorySettings | Omit
        if isinstance(_memory, Omit):
            memory = OMIT
        else:
            memory = SessionMemorySettings.from_dict(_memory)

        def _parse_origin(data: object) -> SessionOrigin | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            origin_type_0 = SessionOrigin.from_dict(data)

            return origin_type_0

        origin = _parse_origin(d.pop("origin", OMIT))

        def _parse_preview(data: object) -> SessionPreview | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            preview_type_0 = SessionPreview.from_dict(data)

            return preview_type_0

        preview = _parse_preview(d.pop("preview", OMIT))

        _purpose = d.pop("purpose", OMIT)
        purpose: SessionPurpose | Omit
        if isinstance(_purpose, Omit):
            purpose = OMIT
        else:
            purpose = SessionPurpose(_purpose)

        def _parse_schedule_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        schedule_id = _parse_schedule_id(d.pop("schedule_id", OMIT))

        def _parse_title(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        title = _parse_title(d.pop("title", OMIT))

        def _parse_private_network_access(data: object) -> PrivateNetworkAccess | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            private_network_access_type_0 = PrivateNetworkAccess(data)

            return private_network_access_type_0

        private_network_access = _parse_private_network_access(d.pop("private_network_access", OMIT))

        session = cls(
            auto_recreate_lost_environment=auto_recreate_lost_environment,
            cost=cost,
            created_at=created_at,
            created_by_id=created_by_id,
            id=id,
            labels=labels,
            last_run_id=last_run_id,
            run_count=run_count,
            unpriced_requests=unpriced_requests,
            updated_at=updated_at,
            version=version,
            workspace_id=workspace_id,
            app_id=app_id,
            memory=memory,
            origin=origin,
            preview=preview,
            purpose=purpose,
            schedule_id=schedule_id,
            title=title,
            private_network_access=private_network_access,
        )

        session.additional_properties = d
        return session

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
