from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.failure import Failure


T = TypeVar("T", bound="SpaceOrganizationStatus")


@_attrs_define(repr=False)
class SpaceOrganizationStatus:
    """
    Attributes:
        active_run_id (None | str | Omit):
        due_at (datetime.datetime | None | Omit):
        failure (Failure | None | Omit):
        history_gap (bool | Omit):
        last_run_id (None | str | Omit):
        pending (bool | Omit):
        processed_seq (int | Omit):
        session_id (None | str | Omit):
    """

    active_run_id: str | Omit | None = OMIT
    due_at: datetime.datetime | Omit | None = OMIT
    failure: Failure | Omit | None = OMIT
    history_gap: bool | Omit = OMIT
    last_run_id: str | Omit | None = OMIT
    pending: bool | Omit = OMIT
    processed_seq: int | Omit = OMIT
    session_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure import Failure

        active_run_id: str | Omit | None
        if isinstance(self.active_run_id, Omit):
            active_run_id = OMIT
        else:
            active_run_id = self.active_run_id

        due_at: str | Omit | None
        if isinstance(self.due_at, Omit):
            due_at = OMIT
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        failure: dict[str, Any] | Omit | None
        if isinstance(self.failure, Omit):
            failure = OMIT
        elif isinstance(self.failure, Failure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        history_gap = self.history_gap

        last_run_id: str | Omit | None
        if isinstance(self.last_run_id, Omit):
            last_run_id = OMIT
        else:
            last_run_id = self.last_run_id

        pending = self.pending

        processed_seq = self.processed_seq

        session_id: str | Omit | None
        if isinstance(self.session_id, Omit):
            session_id = OMIT
        else:
            session_id = self.session_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if active_run_id is not OMIT:
            field_dict["active_run_id"] = active_run_id
        if due_at is not OMIT:
            field_dict["due_at"] = due_at
        if failure is not OMIT:
            field_dict["failure"] = failure
        if history_gap is not OMIT:
            field_dict["history_gap"] = history_gap
        if last_run_id is not OMIT:
            field_dict["last_run_id"] = last_run_id
        if pending is not OMIT:
            field_dict["pending"] = pending
        if processed_seq is not OMIT:
            field_dict["processed_seq"] = processed_seq
        if session_id is not OMIT:
            field_dict["session_id"] = session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure import Failure

        d = dict(src_dict)

        def _parse_active_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        active_run_id = _parse_active_run_id(d.pop("active_run_id", OMIT))

        def _parse_due_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)

                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        due_at = _parse_due_at(d.pop("due_at", OMIT))

        def _parse_failure(data: object) -> Failure | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = Failure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Failure | Omit | None, data)

        failure = _parse_failure(d.pop("failure", OMIT))

        history_gap = d.pop("history_gap", OMIT)

        def _parse_last_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        last_run_id = _parse_last_run_id(d.pop("last_run_id", OMIT))

        pending = d.pop("pending", OMIT)

        processed_seq = d.pop("processed_seq", OMIT)

        def _parse_session_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        session_id = _parse_session_id(d.pop("session_id", OMIT))

        space_organization_status = cls(
            active_run_id=active_run_id,
            due_at=due_at,
            failure=failure,
            history_gap=history_gap,
            last_run_id=last_run_id,
            pending=pending,
            processed_seq=processed_seq,
            session_id=session_id,
        )

        return space_organization_status
