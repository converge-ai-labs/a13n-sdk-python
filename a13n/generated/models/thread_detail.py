from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.thread_detail_origin import ThreadDetailOrigin
from ..models.thread_detail_purpose import ThreadDetailPurpose
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.execution_override import ExecutionOverride
    from ..models.mount_view import MountView
    from ..models.thread_detail_labels import ThreadDetailLabels
    from ..models.thread_detail_mcp_headers import ThreadDetailMcpHeaders


T = TypeVar("T", bound="ThreadDetail")


@_attrs_define(repr=False)
class ThreadDetail:
    """
    Attributes:
        archived_at (datetime.datetime | None):
        created_at (datetime.datetime):
        current_run_id (None | str):
        environment_mounts (list[MountView]):
        id (str):
        labels (ThreadDetailLabels):
        last_run_id (None | str):
        mcp_headers (ThreadDetailMcpHeaders):
        origin (ThreadDetailOrigin):
        origin_run_id (None | str):
        origin_thread_id (None | str):
        origin_tool_call_id (None | str):
        session_id (str):
        subagent (None | str):
        updated_at (datetime.datetime):
        version (int):
        workspace_id (str):
        app_id (None | str | Omit):
        execution (ExecutionOverride | None | Omit):
        purpose (ThreadDetailPurpose | Omit):
        schedule_occurrence_id (None | str | Omit):
    """

    archived_at: datetime.datetime | None
    created_at: datetime.datetime
    current_run_id: str | None
    environment_mounts: list[MountView]
    id: str
    labels: ThreadDetailLabels
    last_run_id: str | None
    mcp_headers: ThreadDetailMcpHeaders
    origin: ThreadDetailOrigin
    origin_run_id: str | None
    origin_thread_id: str | None
    origin_tool_call_id: str | None
    session_id: str
    subagent: str | None
    updated_at: datetime.datetime
    version: int
    workspace_id: str
    app_id: str | Omit | None = OMIT
    execution: ExecutionOverride | Omit | None = OMIT
    purpose: ThreadDetailPurpose | Omit = OMIT
    schedule_occurrence_id: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_override import ExecutionOverride

        archived_at: str | None
        if isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

        created_at = self.created_at.isoformat()

        current_run_id: str | None
        current_run_id = self.current_run_id

        environment_mounts = []
        for environment_mounts_item_data in self.environment_mounts:
            environment_mounts_item = environment_mounts_item_data.to_dict()
            environment_mounts.append(environment_mounts_item)

        id = self.id

        labels = self.labels.to_dict()

        last_run_id: str | None
        last_run_id = self.last_run_id

        mcp_headers = self.mcp_headers.to_dict()

        origin = self.origin.value

        origin_run_id: str | None
        origin_run_id = self.origin_run_id

        origin_thread_id: str | None
        origin_thread_id = self.origin_thread_id

        origin_tool_call_id: str | None
        origin_tool_call_id = self.origin_tool_call_id

        session_id = self.session_id

        subagent: str | None
        subagent = self.subagent

        updated_at = self.updated_at.isoformat()

        version = self.version

        workspace_id = self.workspace_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        purpose: str | Omit = OMIT
        if not isinstance(self.purpose, Omit):
            purpose = self.purpose.value

        schedule_occurrence_id: str | Omit | None
        if isinstance(self.schedule_occurrence_id, Omit):
            schedule_occurrence_id = OMIT
        else:
            schedule_occurrence_id = self.schedule_occurrence_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "archived_at": archived_at,
                "created_at": created_at,
                "current_run_id": current_run_id,
                "environment_mounts": environment_mounts,
                "id": id,
                "labels": labels,
                "last_run_id": last_run_id,
                "mcp_headers": mcp_headers,
                "origin": origin,
                "origin_run_id": origin_run_id,
                "origin_thread_id": origin_thread_id,
                "origin_tool_call_id": origin_tool_call_id,
                "session_id": session_id,
                "subagent": subagent,
                "updated_at": updated_at,
                "version": version,
                "workspace_id": workspace_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if execution is not OMIT:
            field_dict["execution"] = execution
        if purpose is not OMIT:
            field_dict["purpose"] = purpose
        if schedule_occurrence_id is not OMIT:
            field_dict["schedule_occurrence_id"] = schedule_occurrence_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_override import ExecutionOverride
        from ..models.mount_view import MountView
        from ..models.thread_detail_labels import ThreadDetailLabels
        from ..models.thread_detail_mcp_headers import ThreadDetailMcpHeaders

        d = dict(src_dict)

        def _parse_archived_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        archived_at = _parse_archived_at(d.pop("archived_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_current_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        current_run_id = _parse_current_run_id(d.pop("current_run_id"))

        environment_mounts = []
        _environment_mounts = d.pop("environment_mounts")
        for environment_mounts_item_data in _environment_mounts:
            environment_mounts_item = MountView.from_dict(environment_mounts_item_data)

            environment_mounts.append(environment_mounts_item)

        id = d.pop("id")

        labels = ThreadDetailLabels.from_dict(d.pop("labels"))

        def _parse_last_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        last_run_id = _parse_last_run_id(d.pop("last_run_id"))

        mcp_headers = ThreadDetailMcpHeaders.from_dict(d.pop("mcp_headers"))

        origin = ThreadDetailOrigin(d.pop("origin"))

        def _parse_origin_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        origin_run_id = _parse_origin_run_id(d.pop("origin_run_id"))

        def _parse_origin_thread_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        origin_thread_id = _parse_origin_thread_id(d.pop("origin_thread_id"))

        def _parse_origin_tool_call_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        origin_tool_call_id = _parse_origin_tool_call_id(d.pop("origin_tool_call_id"))

        session_id = d.pop("session_id")

        def _parse_subagent(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        subagent = _parse_subagent(d.pop("subagent"))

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

        def _parse_execution(data: object) -> ExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                execution_type_0 = ExecutionOverride.from_dict(data)

                return execution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionOverride | Omit | None, data)

        execution = _parse_execution(d.pop("execution", OMIT))

        _purpose = d.pop("purpose", OMIT)
        purpose: ThreadDetailPurpose | Omit
        if isinstance(_purpose, Omit):
            purpose = OMIT
        else:
            purpose = ThreadDetailPurpose(_purpose)

        def _parse_schedule_occurrence_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        schedule_occurrence_id = _parse_schedule_occurrence_id(d.pop("schedule_occurrence_id", OMIT))

        thread_detail = cls(
            archived_at=archived_at,
            created_at=created_at,
            current_run_id=current_run_id,
            environment_mounts=environment_mounts,
            id=id,
            labels=labels,
            last_run_id=last_run_id,
            mcp_headers=mcp_headers,
            origin=origin,
            origin_run_id=origin_run_id,
            origin_thread_id=origin_thread_id,
            origin_tool_call_id=origin_tool_call_id,
            session_id=session_id,
            subagent=subagent,
            updated_at=updated_at,
            version=version,
            workspace_id=workspace_id,
            app_id=app_id,
            execution=execution,
            purpose=purpose,
            schedule_occurrence_id=schedule_occurrence_id,
        )

        thread_detail.additional_properties = d
        return thread_detail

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
