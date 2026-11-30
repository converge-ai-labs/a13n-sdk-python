from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execution_view_status import ExecutionViewStatus
from ..models.external_execution_kind import ExternalExecutionKind
from ..types import UNSET, Unset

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
        cancel_requested (bool | Unset):
        completed_at (datetime.datetime | None | Unset):
        created_at (datetime.datetime | Unset):
        delivery_acknowledged (bool | Unset):
        error (None | str | Unset):
        external (ExternalExecutionView | None | Unset):
        external_kind (ExternalExecutionKind | None | Unset):
        foreground_released (bool | Unset):
        result_available (bool | Unset):
        status (ExecutionViewStatus | Unset):
        worker_id (None | str | Unset):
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
    cancel_requested: bool | Unset = UNSET
    completed_at: datetime.datetime | Unset | None = UNSET
    created_at: datetime.datetime | Unset = UNSET
    delivery_acknowledged: bool | Unset = UNSET
    error: str | Unset | None = UNSET
    external: ExternalExecutionView | Unset | None = UNSET
    external_kind: ExternalExecutionKind | Unset | None = UNSET
    foreground_released: bool | Unset = UNSET
    result_available: bool | Unset = UNSET
    status: ExecutionViewStatus | Unset = UNSET
    worker_id: str | Unset | None = UNSET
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

        completed_at: str | Unset | None
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        delivery_acknowledged = self.delivery_acknowledged

        error: str | Unset | None
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        external: dict[str, Any] | Unset | None
        if isinstance(self.external, Unset):
            external = UNSET
        elif isinstance(self.external, ExternalExecutionView):
            external = self.external.to_dict()
        else:
            external = self.external

        external_kind: str | Unset | None
        if isinstance(self.external_kind, Unset):
            external_kind = UNSET
        elif isinstance(self.external_kind, ExternalExecutionKind):
            external_kind = self.external_kind.value
        else:
            external_kind = self.external_kind

        foreground_released = self.foreground_released

        result_available = self.result_available

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        worker_id: str | Unset | None
        if isinstance(self.worker_id, Unset):
            worker_id = UNSET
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
        if cancel_requested is not UNSET:
            field_dict["cancel_requested"] = cancel_requested
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if delivery_acknowledged is not UNSET:
            field_dict["delivery_acknowledged"] = delivery_acknowledged
        if error is not UNSET:
            field_dict["error"] = error
        if external is not UNSET:
            field_dict["external"] = external
        if external_kind is not UNSET:
            field_dict["external_kind"] = external_kind
        if foreground_released is not UNSET:
            field_dict["foreground_released"] = foreground_released
        if result_available is not UNSET:
            field_dict["result_available"] = result_available
        if status is not UNSET:
            field_dict["status"] = status
        if worker_id is not UNSET:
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

        cancel_requested = d.pop("cancel_requested", UNSET)

        def _parse_completed_at(data: object) -> datetime.datetime | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Unset | None, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        delivery_acknowledged = d.pop("delivery_acknowledged", UNSET)

        def _parse_error(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_external(data: object) -> ExternalExecutionView | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                external_type_0 = ExternalExecutionView.from_dict(data)

                return external_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalExecutionView | Unset | None, data)

        external = _parse_external(d.pop("external", UNSET))

        def _parse_external_kind(data: object) -> ExternalExecutionKind | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                external_kind_type_0 = ExternalExecutionKind(data)

                return external_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalExecutionKind | Unset | None, data)

        external_kind = _parse_external_kind(d.pop("external_kind", UNSET))

        foreground_released = d.pop("foreground_released", UNSET)

        result_available = d.pop("result_available", UNSET)

        _status = d.pop("status", UNSET)
        status: ExecutionViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ExecutionViewStatus(_status)

        def _parse_worker_id(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        worker_id = _parse_worker_id(d.pop("worker_id", UNSET))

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
