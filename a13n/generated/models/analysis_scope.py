from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AnalysisScope")


@_attrs_define(repr=False)
class AnalysisScope:
    """
    Attributes:
        agent_id (None | str | Omit):
        attribute (list[str] | Omit): Exact key:value selectors on trace roots, combined with AND.
        session_ids (list[str] | Omit):
        started_after (datetime.datetime | None | Omit):
        started_before (datetime.datetime | None | Omit):
        trace_id (None | str | Omit):
    """

    agent_id: str | Omit | None = OMIT
    attribute: list[str] | Omit = OMIT
    session_ids: list[str] | Omit = OMIT
    started_after: datetime.datetime | Omit | None = OMIT
    started_before: datetime.datetime | Omit | None = OMIT
    trace_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_id: str | Omit | None
        if isinstance(self.agent_id, Omit):
            agent_id = OMIT
        else:
            agent_id = self.agent_id

        attribute: list[str] | Omit = OMIT
        if not isinstance(self.attribute, Omit):
            attribute = self.attribute

        session_ids: list[str] | Omit = OMIT
        if not isinstance(self.session_ids, Omit):
            session_ids = self.session_ids

        started_after: str | Omit | None
        if isinstance(self.started_after, Omit):
            started_after = OMIT
        elif isinstance(self.started_after, datetime.datetime):
            started_after = self.started_after.isoformat()
        else:
            started_after = self.started_after

        started_before: str | Omit | None
        if isinstance(self.started_before, Omit):
            started_before = OMIT
        elif isinstance(self.started_before, datetime.datetime):
            started_before = self.started_before.isoformat()
        else:
            started_before = self.started_before

        trace_id: str | Omit | None
        if isinstance(self.trace_id, Omit):
            trace_id = OMIT
        else:
            trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_id is not OMIT:
            field_dict["agent_id"] = agent_id
        if attribute is not OMIT:
            field_dict["attribute"] = attribute
        if session_ids is not OMIT:
            field_dict["session_ids"] = session_ids
        if started_after is not OMIT:
            field_dict["started_after"] = started_after
        if started_before is not OMIT:
            field_dict["started_before"] = started_before
        if trace_id is not OMIT:
            field_dict["trace_id"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agent_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id", OMIT))

        attribute = cast(list[str], d.pop("attribute", OMIT))

        session_ids = cast(list[str], d.pop("session_ids", OMIT))

        def _parse_started_after(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_after_type_0 = datetime.datetime.fromisoformat(data)

                return started_after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        started_after = _parse_started_after(d.pop("started_after", OMIT))

        def _parse_started_before(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_before_type_0 = datetime.datetime.fromisoformat(data)

                return started_before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        started_before = _parse_started_before(d.pop("started_before", OMIT))

        def _parse_trace_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        trace_id = _parse_trace_id(d.pop("trace_id", OMIT))

        analysis_scope = cls(
            agent_id=agent_id,
            attribute=attribute,
            session_ids=session_ids,
            started_after=started_after,
            started_before=started_before,
            trace_id=trace_id,
        )

        return analysis_scope
