from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="EventThreadTarget")


@_attrs_define(repr=False)
class EventThreadTarget:
    """
    Attributes:
        agent_id (str):
        principal_id (str):
        session_id (str):
        agent_revision_id (None | str | Omit):
        instruction (str | Omit):
        mode (Literal['new_thread'] | Omit):
    """

    agent_id: str
    principal_id: str
    session_id: str
    agent_revision_id: str | Omit | None = OMIT
    instruction: str | Omit = OMIT
    mode: Literal["new_thread"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        principal_id = self.principal_id

        session_id = self.session_id

        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        instruction = self.instruction

        mode = self.mode

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "principal_id": principal_id,
                "session_id": session_id,
            }
        )
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if instruction is not OMIT:
            field_dict["instruction"] = instruction
        if mode is not OMIT:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        principal_id = d.pop("principal_id")

        session_id = d.pop("session_id")

        def _parse_agent_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id", OMIT))

        instruction = d.pop("instruction", OMIT)

        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "new_thread" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["new_thread"] | Omit, mode)

        event_thread_target = cls(
            agent_id=agent_id,
            principal_id=principal_id,
            session_id=session_id,
            agent_revision_id=agent_revision_id,
            instruction=instruction,
            mode=mode,
        )

        return event_thread_target
