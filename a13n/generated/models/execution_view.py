from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execution_view_status import ExecutionViewStatus
from ..models.external_execution_kind import ExternalExecutionKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.external_execution_view import ExternalExecutionView


T = TypeVar("T", bound="ExecutionView")


@_attrs_define(repr=False)
class ExecutionView:
    """Attempt identifies the origin. Worker identifies the owner of a worker-backed execution.

    Attributes:
        attempt_id (str):
        cancel_requested_at (datetime.datetime | None):
        execution_id (str):
        expires_at (datetime.datetime | None):
        first_delivered_at (datetime.datetime | None):
        run_id (str):
        thread_id (str):
        tool_call_id (str):
        tool_name (str):
        cancel_requested (bool | Omit):
        completed_at (datetime.datetime | None | Omit):
        created_at (datetime.datetime | Omit):
        delivery_acknowledged (bool | Omit):
        error (None | str | Omit):
        external (ExternalExecutionView | None | Omit):
        external_kind (ExternalExecutionKind | None | Omit):
        foreground_released (bool | Omit):
        result_available (bool | Omit):
        status (ExecutionViewStatus | Omit):
        worker_id (None | str | Omit):
    """

    attempt_id: str
    cancel_requested_at: datetime.datetime | None
    execution_id: str
    expires_at: datetime.datetime | None
    first_delivered_at: datetime.datetime | None
    run_id: str
    thread_id: str
    tool_call_id: str
    tool_name: str
    cancel_requested: bool | Omit = OMIT
    completed_at: datetime.datetime | Omit | None = OMIT
    created_at: datetime.datetime | Omit = OMIT
    delivery_acknowledged: bool | Omit = OMIT
    error: str | Omit | None = OMIT
    external: ExternalExecutionView | Omit | None = OMIT
    external_kind: ExternalExecutionKind | Omit | None = OMIT
    foreground_released: bool | Omit = OMIT
    result_available: bool | Omit = OMIT
    status: ExecutionViewStatus | Omit = OMIT
    worker_id: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.external_execution_view import ExternalExecutionView

        attempt_id = self.attempt_id

        cancel_requested_at: str | None
        if isinstance(self.cancel_requested_at, datetime.datetime):
            cancel_requested_at = self.cancel_requested_at.isoformat()
        else:
            cancel_requested_at = self.cancel_requested_at

        execution_id = self.execution_id

        expires_at: str | None
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        first_delivered_at: str | None
        if isinstance(self.first_delivered_at, datetime.datetime):
            first_delivered_at = self.first_delivered_at.isoformat()
        else:
            first_delivered_at = self.first_delivered_at

        run_id = self.run_id

        thread_id = self.thread_id

        tool_call_id = self.tool_call_id

        tool_name = self.tool_name

        cancel_requested = self.cancel_requested

        completed_at: str | Omit | None
        if isinstance(self.completed_at, Omit):
            completed_at = OMIT
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        created_at: str | Omit = OMIT
        if not isinstance(self.created_at, Omit):
            created_at = self.created_at.isoformat()

        delivery_acknowledged = self.delivery_acknowledged

        error: str | Omit | None
        if isinstance(self.error, Omit):
            error = OMIT
        else:
            error = self.error

        external: dict[str, Any] | Omit | None
        if isinstance(self.external, Omit):
            external = OMIT
        elif isinstance(self.external, ExternalExecutionView):
            external = self.external.to_dict()
        else:
            external = self.external

        external_kind: str | Omit | None
        if isinstance(self.external_kind, Omit):
            external_kind = OMIT
        elif isinstance(self.external_kind, ExternalExecutionKind):
            external_kind = self.external_kind.value
        else:
            external_kind = self.external_kind

        foreground_released = self.foreground_released

        result_available = self.result_available

        status: str | Omit = OMIT
        if not isinstance(self.status, Omit):
            status = self.status.value

        worker_id: str | Omit | None
        if isinstance(self.worker_id, Omit):
            worker_id = OMIT
        else:
            worker_id = self.worker_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt_id": attempt_id,
                "cancel_requested_at": cancel_requested_at,
                "execution_id": execution_id,
                "expires_at": expires_at,
                "first_delivered_at": first_delivered_at,
                "run_id": run_id,
                "thread_id": thread_id,
                "tool_call_id": tool_call_id,
                "tool_name": tool_name,
            }
        )
        if cancel_requested is not OMIT:
            field_dict["cancel_requested"] = cancel_requested
        if completed_at is not OMIT:
            field_dict["completed_at"] = completed_at
        if created_at is not OMIT:
            field_dict["created_at"] = created_at
        if delivery_acknowledged is not OMIT:
            field_dict["delivery_acknowledged"] = delivery_acknowledged
        if error is not OMIT:
            field_dict["error"] = error
        if external is not OMIT:
            field_dict["external"] = external
        if external_kind is not OMIT:
            field_dict["external_kind"] = external_kind
        if foreground_released is not OMIT:
            field_dict["foreground_released"] = foreground_released
        if result_available is not OMIT:
            field_dict["result_available"] = result_available
        if status is not OMIT:
            field_dict["status"] = status
        if worker_id is not OMIT:
            field_dict["worker_id"] = worker_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_execution_view import ExternalExecutionView

        d = dict(src_dict)
        attempt_id = d.pop("attempt_id")

        def _parse_cancel_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancel_requested_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancel_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancel_requested_at = _parse_cancel_requested_at(d.pop("cancel_requested_at"))

        execution_id = d.pop("execution_id")

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_first_delivered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_delivered_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_delivered_at = _parse_first_delivered_at(d.pop("first_delivered_at"))

        run_id = d.pop("run_id")

        thread_id = d.pop("thread_id")

        tool_call_id = d.pop("tool_call_id")

        tool_name = d.pop("tool_name")

        cancel_requested = d.pop("cancel_requested", OMIT)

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

        _created_at = d.pop("created_at", OMIT)
        created_at: datetime.datetime | Omit
        if isinstance(_created_at, Omit):
            created_at = OMIT
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        delivery_acknowledged = d.pop("delivery_acknowledged", OMIT)

        def _parse_error(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        error = _parse_error(d.pop("error", OMIT))

        def _parse_external(data: object) -> ExternalExecutionView | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                external_type_0 = ExternalExecutionView.from_dict(data)

                return external_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalExecutionView | Omit | None, data)

        external = _parse_external(d.pop("external", OMIT))

        def _parse_external_kind(data: object) -> ExternalExecutionKind | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                external_kind_type_0 = ExternalExecutionKind(data)

                return external_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalExecutionKind | Omit | None, data)

        external_kind = _parse_external_kind(d.pop("external_kind", OMIT))

        foreground_released = d.pop("foreground_released", OMIT)

        result_available = d.pop("result_available", OMIT)

        _status = d.pop("status", OMIT)
        status: ExecutionViewStatus | Omit
        if isinstance(_status, Omit):
            status = OMIT
        else:
            status = ExecutionViewStatus(_status)

        def _parse_worker_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        worker_id = _parse_worker_id(d.pop("worker_id", OMIT))

        execution_view = cls(
            attempt_id=attempt_id,
            cancel_requested_at=cancel_requested_at,
            execution_id=execution_id,
            expires_at=expires_at,
            first_delivered_at=first_delivered_at,
            run_id=run_id,
            thread_id=thread_id,
            tool_call_id=tool_call_id,
            tool_name=tool_name,
            cancel_requested=cancel_requested,
            completed_at=completed_at,
            created_at=created_at,
            delivery_acknowledged=delivery_acknowledged,
            error=error,
            external=external,
            external_kind=external_kind,
            foreground_released=foreground_released,
            result_available=result_available,
            status=status,
            worker_id=worker_id,
        )

        execution_view.additional_properties = d
        return execution_view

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
