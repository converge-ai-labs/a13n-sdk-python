from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.run_status import RunStatus
from ..models.run_summary_lineage import RunSummaryLineage
from ..models.run_summary_revision_selection import RunSummaryRevisionSelection
from ..models.trigger import Trigger
from ..models.wait_reason import WaitReason
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.failure_summary import FailureSummary
    from ..models.preview import Preview
    from ..models.schedule_origin import ScheduleOrigin


T = TypeVar("T", bound="RunSummary")


@_attrs_define(repr=False)
class RunSummary:
    """
    Attributes:
        agent_id (str):
        agent_name (None | str):
        agent_revision_id (None | str):
        attempts (int):
        created_at (datetime.datetime):
        current_attempt_id (None | str):
        failure (FailureSummary | None):
        id (str):
        input_ (Preview):
        lineage (RunSummaryLineage):
        max_attempts (int):
        output (Preview):
        parent_run_id (None | str):
        principal_id (str):
        revision_selection (RunSummaryRevisionSelection):
        sealed_at (datetime.datetime | None):
        session_id (str):
        source_entry_id (None | str):
        started_at (datetime.datetime | None):
        status (RunStatus):
        thread_id (str):
        trigger (Trigger):
        updated_at (datetime.datetime):
        usage (Preview):
        version (int):
        wait_reason (None | WaitReason):
        workspace_id (str):
        app_id (None | str | Omit):
        omitted_sections (list[str] | Omit):
        schedule_origin (None | ScheduleOrigin | Omit):
        trigger_app_id (None | str | Omit):
        view (Literal['compact'] | Omit):
    """

    agent_id: str
    agent_name: str | None
    agent_revision_id: str | None
    attempts: int
    created_at: datetime.datetime
    current_attempt_id: str | None
    failure: FailureSummary | None
    id: str
    input_: Preview
    lineage: RunSummaryLineage
    max_attempts: int
    output: Preview
    parent_run_id: str | None
    principal_id: str
    revision_selection: RunSummaryRevisionSelection
    sealed_at: datetime.datetime | None
    session_id: str
    source_entry_id: str | None
    started_at: datetime.datetime | None
    status: RunStatus
    thread_id: str
    trigger: Trigger
    updated_at: datetime.datetime
    usage: Preview
    version: int
    wait_reason: WaitReason | None
    workspace_id: str
    app_id: str | Omit | None = OMIT
    omitted_sections: list[str] | Omit = OMIT
    schedule_origin: ScheduleOrigin | Omit | None = OMIT
    trigger_app_id: str | Omit | None = OMIT
    view: Literal["compact"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure_summary import FailureSummary
        from ..models.schedule_origin import ScheduleOrigin

        agent_id = self.agent_id

        agent_name: str | None
        agent_name = self.agent_name

        agent_revision_id: str | None
        agent_revision_id = self.agent_revision_id

        attempts = self.attempts

        created_at = self.created_at.isoformat()

        current_attempt_id: str | None
        current_attempt_id = self.current_attempt_id

        failure: dict[str, Any] | None
        if isinstance(self.failure, FailureSummary):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        id = self.id

        input_ = self.input_.to_dict()

        lineage = self.lineage.value

        max_attempts = self.max_attempts

        output = self.output.to_dict()

        parent_run_id: str | None
        parent_run_id = self.parent_run_id

        principal_id = self.principal_id

        revision_selection = self.revision_selection.value

        sealed_at: str | None
        if isinstance(self.sealed_at, datetime.datetime):
            sealed_at = self.sealed_at.isoformat()
        else:
            sealed_at = self.sealed_at

        session_id = self.session_id

        source_entry_id: str | None
        source_entry_id = self.source_entry_id

        started_at: str | None
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        status = self.status.value

        thread_id = self.thread_id

        trigger = self.trigger.value

        updated_at = self.updated_at.isoformat()

        usage = self.usage.to_dict()

        version = self.version

        wait_reason: str | None
        if isinstance(self.wait_reason, WaitReason):
            wait_reason = self.wait_reason.value
        else:
            wait_reason = self.wait_reason

        workspace_id = self.workspace_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        omitted_sections: list[str] | Omit = OMIT
        if not isinstance(self.omitted_sections, Omit):
            omitted_sections = self.omitted_sections

        schedule_origin: dict[str, Any] | Omit | None
        if isinstance(self.schedule_origin, Omit):
            schedule_origin = OMIT
        elif isinstance(self.schedule_origin, ScheduleOrigin):
            schedule_origin = self.schedule_origin.to_dict()
        else:
            schedule_origin = self.schedule_origin

        trigger_app_id: str | Omit | None
        if isinstance(self.trigger_app_id, Omit):
            trigger_app_id = OMIT
        else:
            trigger_app_id = self.trigger_app_id

        view = self.view

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "agent_name": agent_name,
                "agent_revision_id": agent_revision_id,
                "attempts": attempts,
                "created_at": created_at,
                "current_attempt_id": current_attempt_id,
                "failure": failure,
                "id": id,
                "input": input_,
                "lineage": lineage,
                "max_attempts": max_attempts,
                "output": output,
                "parent_run_id": parent_run_id,
                "principal_id": principal_id,
                "revision_selection": revision_selection,
                "sealed_at": sealed_at,
                "session_id": session_id,
                "source_entry_id": source_entry_id,
                "started_at": started_at,
                "status": status,
                "thread_id": thread_id,
                "trigger": trigger,
                "updated_at": updated_at,
                "usage": usage,
                "version": version,
                "wait_reason": wait_reason,
                "workspace_id": workspace_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if omitted_sections is not OMIT:
            field_dict["omitted_sections"] = omitted_sections
        if schedule_origin is not OMIT:
            field_dict["schedule_origin"] = schedule_origin
        if trigger_app_id is not OMIT:
            field_dict["trigger_app_id"] = trigger_app_id
        if view is not OMIT:
            field_dict["view"] = view

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure_summary import FailureSummary
        from ..models.preview import Preview
        from ..models.schedule_origin import ScheduleOrigin

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        def _parse_agent_name(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_name = _parse_agent_name(d.pop("agent_name"))

        def _parse_agent_revision_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id"))

        attempts = d.pop("attempts")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_current_attempt_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        current_attempt_id = _parse_current_attempt_id(d.pop("current_attempt_id"))

        def _parse_failure(data: object) -> FailureSummary | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = FailureSummary.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FailureSummary | None, data)

        failure = _parse_failure(d.pop("failure"))

        id = d.pop("id")

        input_ = Preview.from_dict(d.pop("input"))

        lineage = RunSummaryLineage(d.pop("lineage"))

        max_attempts = d.pop("max_attempts")

        output = Preview.from_dict(d.pop("output"))

        def _parse_parent_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        parent_run_id = _parse_parent_run_id(d.pop("parent_run_id"))

        principal_id = d.pop("principal_id")

        revision_selection = RunSummaryRevisionSelection(d.pop("revision_selection"))

        def _parse_sealed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sealed_at_type_0 = datetime.datetime.fromisoformat(data)

                return sealed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sealed_at = _parse_sealed_at(d.pop("sealed_at"))

        session_id = d.pop("session_id")

        def _parse_source_entry_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        source_entry_id = _parse_source_entry_id(d.pop("source_entry_id"))

        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("started_at"))

        status = RunStatus(d.pop("status"))

        thread_id = d.pop("thread_id")

        trigger = Trigger(d.pop("trigger"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        usage = Preview.from_dict(d.pop("usage"))

        version = d.pop("version")

        def _parse_wait_reason(data: object) -> WaitReason | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                wait_reason_type_0 = WaitReason(data)

                return wait_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(WaitReason | None, data)

        wait_reason = _parse_wait_reason(d.pop("wait_reason"))

        workspace_id = d.pop("workspace_id")

        def _parse_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        app_id = _parse_app_id(d.pop("app_id", OMIT))

        omitted_sections = cast(list[str], d.pop("omitted_sections", OMIT))

        def _parse_schedule_origin(data: object) -> ScheduleOrigin | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_origin_type_0 = ScheduleOrigin.from_dict(data)

                return schedule_origin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ScheduleOrigin | Omit | None, data)

        schedule_origin = _parse_schedule_origin(d.pop("schedule_origin", OMIT))

        def _parse_trigger_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        trigger_app_id = _parse_trigger_app_id(d.pop("trigger_app_id", OMIT))

        view = cast(Literal["compact"] | Omit, d.pop("view", OMIT))
        if view != "compact" and not isinstance(view, Omit):
            raise ValueError(f"view must match const 'compact', got '{view}'")

        run_summary = cls(
            agent_id=agent_id,
            agent_name=agent_name,
            agent_revision_id=agent_revision_id,
            attempts=attempts,
            created_at=created_at,
            current_attempt_id=current_attempt_id,
            failure=failure,
            id=id,
            input_=input_,
            lineage=lineage,
            max_attempts=max_attempts,
            output=output,
            parent_run_id=parent_run_id,
            principal_id=principal_id,
            revision_selection=revision_selection,
            sealed_at=sealed_at,
            session_id=session_id,
            source_entry_id=source_entry_id,
            started_at=started_at,
            status=status,
            thread_id=thread_id,
            trigger=trigger,
            updated_at=updated_at,
            usage=usage,
            version=version,
            wait_reason=wait_reason,
            workspace_id=workspace_id,
            app_id=app_id,
            omitted_sections=omitted_sections,
            schedule_origin=schedule_origin,
            trigger_app_id=trigger_app_id,
            view=view,
        )

        run_summary.additional_properties = d
        return run_summary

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
