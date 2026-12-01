from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delivery import Delivery
from ..models.entry_status import EntryStatus
from ..models.inbox_entry_kind import InboxEntryKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.failure import Failure
    from ..models.inbox_entry_input import InboxEntryInput
    from ..models.run_options_output import RunOptionsOutput


T = TypeVar("T", bound="InboxEntry")


@_attrs_define(repr=False)
class InboxEntry:
    """
    Attributes:
        agent_id (None | str):
        agent_revision_id (None | str):
        assigned_run_id (None | str):
        child_run_id (None | str):
        created_at (datetime.datetime):
        delivery (Delivery):
        failure (Failure | None):
        finished_at (datetime.datetime | None):
        id (str):
        incorporated_checkpoint_seq (int | None):
        input_ (InboxEntryInput):
        kind (InboxEntryKind):
        options (RunOptionsOutput): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
        origin_run_id (None | str):
        position (int):
        principal_id (str):
        status (EntryStatus):
        thread_id (str):
        app_id (None | str | Omit):
        blocked_by_run_id (None | str | Omit):
    """

    agent_id: str | None
    agent_revision_id: str | None
    assigned_run_id: str | None
    child_run_id: str | None
    created_at: datetime.datetime
    delivery: Delivery
    failure: Failure | None
    finished_at: datetime.datetime | None
    id: str
    incorporated_checkpoint_seq: int | None
    input_: InboxEntryInput
    kind: InboxEntryKind
    options: RunOptionsOutput
    origin_run_id: str | None
    position: int
    principal_id: str
    status: EntryStatus
    thread_id: str
    app_id: str | Omit | None = OMIT
    blocked_by_run_id: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure import Failure

        agent_id: str | None
        agent_id = self.agent_id

        agent_revision_id: str | None
        agent_revision_id = self.agent_revision_id

        assigned_run_id: str | None
        assigned_run_id = self.assigned_run_id

        child_run_id: str | None
        child_run_id = self.child_run_id

        created_at = self.created_at.isoformat()

        delivery = self.delivery.value

        failure: dict[str, Any] | None
        if isinstance(self.failure, Failure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        finished_at: str | None
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        id = self.id

        incorporated_checkpoint_seq: int | None
        incorporated_checkpoint_seq = self.incorporated_checkpoint_seq

        input_ = self.input_.to_dict()

        kind = self.kind.value

        options = self.options.to_dict()

        origin_run_id: str | None
        origin_run_id = self.origin_run_id

        position = self.position

        principal_id = self.principal_id

        status = self.status.value

        thread_id = self.thread_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        blocked_by_run_id: str | Omit | None
        if isinstance(self.blocked_by_run_id, Omit):
            blocked_by_run_id = OMIT
        else:
            blocked_by_run_id = self.blocked_by_run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "agent_revision_id": agent_revision_id,
                "assigned_run_id": assigned_run_id,
                "child_run_id": child_run_id,
                "created_at": created_at,
                "delivery": delivery,
                "failure": failure,
                "finished_at": finished_at,
                "id": id,
                "incorporated_checkpoint_seq": incorporated_checkpoint_seq,
                "input": input_,
                "kind": kind,
                "options": options,
                "origin_run_id": origin_run_id,
                "position": position,
                "principal_id": principal_id,
                "status": status,
                "thread_id": thread_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if blocked_by_run_id is not OMIT:
            field_dict["blocked_by_run_id"] = blocked_by_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure import Failure
        from ..models.inbox_entry_input import InboxEntryInput
        from ..models.run_options_output import RunOptionsOutput

        d = dict(src_dict)

        def _parse_agent_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id"))

        def _parse_agent_revision_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id"))

        def _parse_assigned_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        assigned_run_id = _parse_assigned_run_id(d.pop("assigned_run_id"))

        def _parse_child_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        child_run_id = _parse_child_run_id(d.pop("child_run_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        delivery = Delivery(d.pop("delivery"))

        def _parse_failure(data: object) -> Failure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = Failure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Failure | None, data)

        failure = _parse_failure(d.pop("failure"))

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

        def _parse_incorporated_checkpoint_seq(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        incorporated_checkpoint_seq = _parse_incorporated_checkpoint_seq(d.pop("incorporated_checkpoint_seq"))

        input_ = InboxEntryInput.from_dict(d.pop("input"))

        kind = InboxEntryKind(d.pop("kind"))

        options = RunOptionsOutput.from_dict(d.pop("options"))

        def _parse_origin_run_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        origin_run_id = _parse_origin_run_id(d.pop("origin_run_id"))

        position = d.pop("position")

        principal_id = d.pop("principal_id")

        status = EntryStatus(d.pop("status"))

        thread_id = d.pop("thread_id")

        def _parse_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        app_id = _parse_app_id(d.pop("app_id", OMIT))

        def _parse_blocked_by_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        blocked_by_run_id = _parse_blocked_by_run_id(d.pop("blocked_by_run_id", OMIT))

        inbox_entry = cls(
            agent_id=agent_id,
            agent_revision_id=agent_revision_id,
            assigned_run_id=assigned_run_id,
            child_run_id=child_run_id,
            created_at=created_at,
            delivery=delivery,
            failure=failure,
            finished_at=finished_at,
            id=id,
            incorporated_checkpoint_seq=incorporated_checkpoint_seq,
            input_=input_,
            kind=kind,
            options=options,
            origin_run_id=origin_run_id,
            position=position,
            principal_id=principal_id,
            status=status,
            thread_id=thread_id,
            app_id=app_id,
            blocked_by_run_id=blocked_by_run_id,
        )

        inbox_entry.additional_properties = d
        return inbox_entry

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
