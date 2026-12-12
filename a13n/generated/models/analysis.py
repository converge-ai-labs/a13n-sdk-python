from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.analysis_trigger import AnalysisTrigger
from ..models.preset import Preset

if TYPE_CHECKING:
    from ..models.analysis_scope import AnalysisScope


T = TypeVar("T", bound="Analysis")


@_attrs_define(repr=False)
class Analysis:
    """
    Attributes:
        agent_id (None | str):
        auto_reopen (bool):
        cited_trace_count (int):
        created_at (datetime.datetime):
        finding_count (int):
        focus_after (datetime.datetime | None):
        focus_before (datetime.datetime | None):
        id (str):
        instructions (str):
        presets (list[Preset]):
        previous_analysis_id (None | str):
        read_trace_ids (list[str]):
        recurrence_count (int):
        run_id (str):
        run_status (str):
        scope (AnalysisScope):
        session_id (str):
        thread_id (str):
        trigger (AnalysisTrigger):
    """

    agent_id: str | None
    auto_reopen: bool
    cited_trace_count: int
    created_at: datetime.datetime
    finding_count: int
    focus_after: datetime.datetime | None
    focus_before: datetime.datetime | None
    id: str
    instructions: str
    presets: list[Preset]
    previous_analysis_id: str | None
    read_trace_ids: list[str]
    recurrence_count: int
    run_id: str
    run_status: str
    scope: AnalysisScope
    session_id: str
    thread_id: str
    trigger: AnalysisTrigger
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id: str | None
        agent_id = self.agent_id

        auto_reopen = self.auto_reopen

        cited_trace_count = self.cited_trace_count

        created_at = self.created_at.isoformat()

        finding_count = self.finding_count

        focus_after: str | None
        if isinstance(self.focus_after, datetime.datetime):
            focus_after = self.focus_after.isoformat()
        else:
            focus_after = self.focus_after

        focus_before: str | None
        if isinstance(self.focus_before, datetime.datetime):
            focus_before = self.focus_before.isoformat()
        else:
            focus_before = self.focus_before

        id = self.id

        instructions = self.instructions

        presets = []
        for presets_item_data in self.presets:
            presets_item = presets_item_data.value
            presets.append(presets_item)

        previous_analysis_id: str | None
        previous_analysis_id = self.previous_analysis_id

        read_trace_ids = self.read_trace_ids

        recurrence_count = self.recurrence_count

        run_id = self.run_id

        run_status = self.run_status

        scope = self.scope.to_dict()

        session_id = self.session_id

        thread_id = self.thread_id

        trigger = self.trigger.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "auto_reopen": auto_reopen,
                "cited_trace_count": cited_trace_count,
                "created_at": created_at,
                "finding_count": finding_count,
                "focus_after": focus_after,
                "focus_before": focus_before,
                "id": id,
                "instructions": instructions,
                "presets": presets,
                "previous_analysis_id": previous_analysis_id,
                "read_trace_ids": read_trace_ids,
                "recurrence_count": recurrence_count,
                "run_id": run_id,
                "run_status": run_status,
                "scope": scope,
                "session_id": session_id,
                "thread_id": thread_id,
                "trigger": trigger,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analysis_scope import AnalysisScope

        d = dict(src_dict)

        def _parse_agent_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id"))

        auto_reopen = d.pop("auto_reopen")

        cited_trace_count = d.pop("cited_trace_count")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        finding_count = d.pop("finding_count")

        def _parse_focus_after(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                focus_after_type_0 = datetime.datetime.fromisoformat(data)

                return focus_after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        focus_after = _parse_focus_after(d.pop("focus_after"))

        def _parse_focus_before(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                focus_before_type_0 = datetime.datetime.fromisoformat(data)

                return focus_before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        focus_before = _parse_focus_before(d.pop("focus_before"))

        id = d.pop("id")

        instructions = d.pop("instructions")

        presets = []
        _presets = d.pop("presets")
        for presets_item_data in _presets:
            presets_item = Preset(presets_item_data)

            presets.append(presets_item)

        def _parse_previous_analysis_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        previous_analysis_id = _parse_previous_analysis_id(d.pop("previous_analysis_id"))

        read_trace_ids = cast(list[str], d.pop("read_trace_ids"))

        recurrence_count = d.pop("recurrence_count")

        run_id = d.pop("run_id")

        run_status = d.pop("run_status")

        scope = AnalysisScope.from_dict(d.pop("scope"))

        session_id = d.pop("session_id")

        thread_id = d.pop("thread_id")

        trigger = AnalysisTrigger(d.pop("trigger"))

        analysis = cls(
            agent_id=agent_id,
            auto_reopen=auto_reopen,
            cited_trace_count=cited_trace_count,
            created_at=created_at,
            finding_count=finding_count,
            focus_after=focus_after,
            focus_before=focus_before,
            id=id,
            instructions=instructions,
            presets=presets,
            previous_analysis_id=previous_analysis_id,
            read_trace_ids=read_trace_ids,
            recurrence_count=recurrence_count,
            run_id=run_id,
            run_status=run_status,
            scope=scope,
            session_id=session_id,
            thread_id=thread_id,
            trigger=trigger,
        )

        analysis.additional_properties = d
        return analysis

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
