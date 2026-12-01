from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.schedule_target_mode import ScheduleTargetMode
from ..types import OMIT, Omit

T = TypeVar("T", bound="ScheduleTarget")


@_attrs_define(repr=False)
class ScheduleTarget:
    """Omitted IDs create a session and, for thread mode, one empty reusable thread.

    Attributes:
        mode (ScheduleTargetMode | Omit):
        session_id (None | str | Omit):
        thread_id (None | str | Omit):
    """

    mode: ScheduleTargetMode | Omit = OMIT
    session_id: str | Omit | None = OMIT
    thread_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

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
        if mode is not OMIT:
            field_dict["mode"] = mode
        if session_id is not OMIT:
            field_dict["session_id"] = session_id
        if thread_id is not OMIT:
            field_dict["thread_id"] = thread_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", OMIT)
        mode: ScheduleTargetMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = ScheduleTargetMode(_mode)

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

        schedule_target = cls(
            mode=mode,
            session_id=session_id,
            thread_id=thread_id,
        )

        return schedule_target
