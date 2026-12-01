from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="SubscriptionFilter")


@_attrs_define(repr=False)
class SubscriptionFilter:
    """Absent fields match every event; a specified identity must exist and match.

    Attributes:
        agent_id (None | str | Omit):
        schedule_id (None | str | Omit):
        session_id (None | str | Omit):
        thread_id (None | str | Omit):
    """

    agent_id: str | Omit | None = OMIT
    schedule_id: str | Omit | None = OMIT
    session_id: str | Omit | None = OMIT
    thread_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_id: str | Omit | None
        if isinstance(self.agent_id, Omit):
            agent_id = OMIT
        else:
            agent_id = self.agent_id

        schedule_id: str | Omit | None
        if isinstance(self.schedule_id, Omit):
            schedule_id = OMIT
        else:
            schedule_id = self.schedule_id

        session_id: str | Omit | None
        if isinstance(self.session_id, Omit):
            session_id = OMIT
        else:
            session_id = self.session_id

        thread_id: str | Omit | None
        if isinstance(self.thread_id, Omit):
            thread_id = OMIT
        else:
            thread_id = self.thread_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_id is not OMIT:
            field_dict["agent_id"] = agent_id
        if schedule_id is not OMIT:
            field_dict["schedule_id"] = schedule_id
        if session_id is not OMIT:
            field_dict["session_id"] = session_id
        if thread_id is not OMIT:
            field_dict["thread_id"] = thread_id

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

        def _parse_schedule_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        schedule_id = _parse_schedule_id(d.pop("schedule_id", OMIT))

        def _parse_session_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        session_id = _parse_session_id(d.pop("session_id", OMIT))

        def _parse_thread_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        thread_id = _parse_thread_id(d.pop("thread_id", OMIT))

        subscription_filter = cls(
            agent_id=agent_id,
            schedule_id=schedule_id,
            session_id=session_id,
            thread_id=thread_id,
        )

        return subscription_filter
