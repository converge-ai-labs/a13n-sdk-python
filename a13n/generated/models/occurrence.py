from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.occurrence_execution_outcome_type_0 import OccurrenceExecutionOutcomeType0
from ..models.occurrence_status import OccurrenceStatus
from ..models.schedule_trigger import ScheduleTrigger
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.occurrence_execution import OccurrenceExecution
    from ..models.occurrence_snapshot import OccurrenceSnapshot


T = TypeVar("T", bound="Occurrence")


@_attrs_define(repr=False)
class Occurrence:
    """
    Attributes:
        covered_from_at (datetime.datetime | None):
        created_at (datetime.datetime):
        deadline_at (datetime.datetime):
        dispatch_attempts (int):
        entry_id (None | str):
        finished_at (datetime.datetime | None):
        id (str):
        last_error (None | str):
        next_attempt_at (datetime.datetime | None):
        principal_id (str):
        reason (None | str):
        requested_by_id (None | str):
        schedule_id (str):
        schedule_version (int):
        scheduled_at (datetime.datetime | None):
        session_id (str):
        snapshot (OccurrenceSnapshot):
        status (OccurrenceStatus):
        thread_id (None | str):
        trigger (ScheduleTrigger):
        updated_at (datetime.datetime):
        version (int):
        app_id (None | str | Omit):
        completed_at (datetime.datetime | None | Omit):
        completion_run_id (None | str | Omit):
        execution (None | OccurrenceExecution | Omit):
        execution_outcome (None | OccurrenceExecutionOutcomeType0 | Omit):
    """

    covered_from_at: datetime.datetime | None
    created_at: datetime.datetime
    deadline_at: datetime.datetime
    dispatch_attempts: int
    entry_id: str | None
    finished_at: datetime.datetime | None
    id: str
    last_error: str | None
    next_attempt_at: datetime.datetime | None
    principal_id: str
    reason: str | None
    requested_by_id: str | None
    schedule_id: str
    schedule_version: int
    scheduled_at: datetime.datetime | None
    session_id: str
    snapshot: OccurrenceSnapshot
    status: OccurrenceStatus
    thread_id: str | None
    trigger: ScheduleTrigger
    updated_at: datetime.datetime
    version: int
    app_id: str | Omit | None = OMIT
    completed_at: datetime.datetime | Omit | None = OMIT
    completion_run_id: str | Omit | None = OMIT
    execution: OccurrenceExecution | Omit | None = OMIT
    execution_outcome: OccurrenceExecutionOutcomeType0 | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.occurrence_execution import OccurrenceExecution

        covered_from_at: str | None
        if isinstance(self.covered_from_at, datetime.datetime):
            covered_from_at = self.covered_from_at.isoformat()
        else:
            covered_from_at = self.covered_from_at

        created_at = self.created_at.isoformat()

        deadline_at = self.deadline_at.isoformat()

        dispatch_attempts = self.dispatch_attempts

        entry_id: str | None
        entry_id = self.entry_id

        finished_at: str | None
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        id = self.id

        last_error: str | None
        last_error = self.last_error

        next_attempt_at: str | None
        if isinstance(self.next_attempt_at, datetime.datetime):
            next_attempt_at = self.next_attempt_at.isoformat()
        else:
            next_attempt_at = self.next_attempt_at

        principal_id = self.principal_id

        reason: str | None
        reason = self.reason

        requested_by_id: str | None
        requested_by_id = self.requested_by_id

        schedule_id = self.schedule_id

        schedule_version = self.schedule_version

        scheduled_at: str | None
        if isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        session_id = self.session_id

        snapshot = self.snapshot.to_dict()

        status = self.status.value

        thread_id: str | None
        thread_id = self.thread_id

        trigger = self.trigger.value

        updated_at = self.updated_at.isoformat()

        version = self.version

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        completed_at: str | Omit | None
        if isinstance(self.completed_at, Omit):
            completed_at = OMIT
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        completion_run_id: str | Omit | None
        if isinstance(self.completion_run_id, Omit):
            completion_run_id = OMIT
        else:
            completion_run_id = self.completion_run_id

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, OccurrenceExecution):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        execution_outcome: str | Omit | None
        if isinstance(self.execution_outcome, Omit):
            execution_outcome = OMIT
        elif isinstance(self.execution_outcome, OccurrenceExecutionOutcomeType0):
            execution_outcome = self.execution_outcome.value
        else:
            execution_outcome = self.execution_outcome

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "covered_from_at": covered_from_at,
                "created_at": created_at,
                "deadline_at": deadline_at,
                "dispatch_attempts": dispatch_attempts,
                "entry_id": entry_id,
                "finished_at": finished_at,
                "id": id,
                "last_error": last_error,
                "next_attempt_at": next_attempt_at,
                "principal_id": principal_id,
                "reason": reason,
                "requested_by_id": requested_by_id,
                "schedule_id": schedule_id,
                "schedule_version": schedule_version,
                "scheduled_at": scheduled_at,
                "session_id": session_id,
                "snapshot": snapshot,
                "status": status,
                "thread_id": thread_id,
                "trigger": trigger,
                "updated_at": updated_at,
                "version": version,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if completed_at is not OMIT:
            field_dict["completed_at"] = completed_at
        if completion_run_id is not OMIT:
            field_dict["completion_run_id"] = completion_run_id
        if execution is not OMIT:
            field_dict["execution"] = execution
        if execution_outcome is not OMIT:
            field_dict["execution_outcome"] = execution_outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.occurrence_execution import OccurrenceExecution
        from ..models.occurrence_snapshot import OccurrenceSnapshot

        d = dict(src_dict)

        def _parse_covered_from_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                covered_from_at_type_0 = datetime.datetime.fromisoformat(data)

                return covered_from_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        covered_from_at = _parse_covered_from_at(d.pop("covered_from_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        deadline_at = datetime.datetime.fromisoformat(d.pop("deadline_at"))

        dispatch_attempts = d.pop("dispatch_attempts")

        def _parse_entry_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        entry_id = _parse_entry_id(d.pop("entry_id"))

        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        id = d.pop("id")

        def _parse_last_error(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        last_error = _parse_last_error(d.pop("last_error"))

        def _parse_next_attempt_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("next_attempt_at"))

        principal_id = d.pop("principal_id")

        def _parse_reason(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_requested_by_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        requested_by_id = _parse_requested_by_id(d.pop("requested_by_id"))

        schedule_id = d.pop("schedule_id")

        schedule_version = d.pop("schedule_version")

        def _parse_scheduled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduled_at"))

        session_id = d.pop("session_id")

        snapshot = OccurrenceSnapshot.from_dict(d.pop("snapshot"))

        status = OccurrenceStatus(d.pop("status"))

        def _parse_thread_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        thread_id = _parse_thread_id(d.pop("thread_id"))

        trigger = ScheduleTrigger(d.pop("trigger"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        def _parse_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        app_id = _parse_app_id(d.pop("app_id", OMIT))

        def _parse_completed_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at", OMIT))

        def _parse_completion_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        completion_run_id = _parse_completion_run_id(d.pop("completion_run_id", OMIT))

        def _parse_execution(data: object) -> OccurrenceExecution | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                execution_type_0 = OccurrenceExecution.from_dict(data)

                return execution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(OccurrenceExecution | Omit | None, data)

        execution = _parse_execution(d.pop("execution", OMIT))

        def _parse_execution_outcome(data: object) -> OccurrenceExecutionOutcomeType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                execution_outcome_type_0 = OccurrenceExecutionOutcomeType0(data)

                return execution_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(OccurrenceExecutionOutcomeType0 | Omit | None, data)

        execution_outcome = _parse_execution_outcome(d.pop("execution_outcome", OMIT))

        occurrence = cls(
            covered_from_at=covered_from_at,
            created_at=created_at,
            deadline_at=deadline_at,
            dispatch_attempts=dispatch_attempts,
            entry_id=entry_id,
            finished_at=finished_at,
            id=id,
            last_error=last_error,
            next_attempt_at=next_attempt_at,
            principal_id=principal_id,
            reason=reason,
            requested_by_id=requested_by_id,
            schedule_id=schedule_id,
            schedule_version=schedule_version,
            scheduled_at=scheduled_at,
            session_id=session_id,
            snapshot=snapshot,
            status=status,
            thread_id=thread_id,
            trigger=trigger,
            updated_at=updated_at,
            version=version,
            app_id=app_id,
            completed_at=completed_at,
            completion_run_id=completion_run_id,
            execution=execution,
            execution_outcome=execution_outcome,
        )

        return occurrence

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
