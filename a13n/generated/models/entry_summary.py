from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.entry_status import EntryStatus
from ..models.entry_summary_delivery import EntrySummaryDelivery
from ..models.entry_summary_kind import EntrySummaryKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.failure_summary import FailureSummary
    from ..models.preview import Preview


T = TypeVar("T", bound="EntrySummary")


@_attrs_define(repr=False)
class EntrySummary:
    """
    Attributes:
        agent_id (None | str):
        agent_revision_id (None | str):
        assigned_run_id (None | str):
        child_run_id (None | str):
        created_at (datetime.datetime):
        delivery (EntrySummaryDelivery):
        failure (FailureSummary | None):
        finished_at (datetime.datetime | None):
        id (str):
        input_ (Preview):
        kind (EntrySummaryKind):
        origin_run_id (None | str):
        position (int):
        principal_id (str):
        status (EntryStatus):
        thread_id (str):
        app_id (None | str | Omit):
        blocked_by_run_id (None | str | Omit):
        omitted_sections (list[str] | Omit):
        view (Literal['compact'] | Omit):
    """

    agent_id: str | None
    agent_revision_id: str | None
    assigned_run_id: str | None
    child_run_id: str | None
    created_at: datetime.datetime
    delivery: EntrySummaryDelivery
    failure: FailureSummary | None
    finished_at: datetime.datetime | None
    id: str
    input_: Preview
    kind: EntrySummaryKind
    origin_run_id: str | None
    position: int
    principal_id: str
    status: EntryStatus
    thread_id: str
    app_id: str | Omit | None = OMIT
    blocked_by_run_id: str | Omit | None = OMIT
    omitted_sections: list[str] | Omit = OMIT
    view: Literal["compact"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure_summary import FailureSummary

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
        if isinstance(self.failure, FailureSummary):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        finished_at: str | None
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        id = self.id

        input_ = self.input_.to_dict()

        kind = self.kind.value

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

        omitted_sections: list[str] | Omit = OMIT
        if not isinstance(self.omitted_sections, Omit):
            omitted_sections = self.omitted_sections

        view = self.view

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
                "input": input_,
                "kind": kind,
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
        if omitted_sections is not OMIT:
            field_dict["omitted_sections"] = omitted_sections
        if view is not OMIT:
            field_dict["view"] = view

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure_summary import FailureSummary
        from ..models.preview import Preview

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

        delivery = EntrySummaryDelivery(d.pop("delivery"))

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

        input_ = Preview.from_dict(d.pop("input"))

        kind = EntrySummaryKind(d.pop("kind"))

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

        omitted_sections = cast(list[str], d.pop("omitted_sections", OMIT))

        view = cast(Literal["compact"] | Omit, d.pop("view", OMIT))
        if view != "compact" and not isinstance(view, Omit):
            raise ValueError(f"view must match const 'compact', got '{view}'")

        entry_summary = cls(
            agent_id=agent_id,
            agent_revision_id=agent_revision_id,
            assigned_run_id=assigned_run_id,
            child_run_id=child_run_id,
            created_at=created_at,
            delivery=delivery,
            failure=failure,
            finished_at=finished_at,
            id=id,
            input_=input_,
            kind=kind,
            origin_run_id=origin_run_id,
            position=position,
            principal_id=principal_id,
            status=status,
            thread_id=thread_id,
            app_id=app_id,
            blocked_by_run_id=blocked_by_run_id,
            omitted_sections=omitted_sections,
            view=view,
        )

        entry_summary.additional_properties = d
        return entry_summary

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
