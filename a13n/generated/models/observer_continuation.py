from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.observer_state import ObserverState


T = TypeVar("T", bound="ObserverContinuation")


@_attrs_define(repr=False)
class ObserverContinuation:
    """Native conversion cursors required to resume mid-part, without raw history.

    Attributes:
        run_id (None | str | Omit):
        state (ObserverState | Omit):
        thread_id (None | str | Omit):
    """

    run_id: str | Omit | None = OMIT
    state: ObserverState | Omit = OMIT
    thread_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        run_id: str | Omit | None
        if isinstance(self.run_id, Omit):
            run_id = OMIT
        else:
            run_id = self.run_id

        state: dict[str, Any] | Omit = OMIT
        if not isinstance(self.state, Omit):
            state = self.state.to_dict()

        thread_id: str | Omit | None
        if isinstance(self.thread_id, Omit):
            thread_id = OMIT
        else:
            thread_id = self.thread_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if run_id is not OMIT:
            field_dict["run_id"] = run_id
        if state is not OMIT:
            field_dict["state"] = state
        if thread_id is not OMIT:
            field_dict["thread_id"] = thread_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.observer_state import ObserverState

        d = dict(src_dict)

        def _parse_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        run_id = _parse_run_id(d.pop("run_id", OMIT))

        _state = d.pop("state", OMIT)
        state: ObserverState | Omit
        if isinstance(_state, Omit):
            state = OMIT
        else:
            state = ObserverState.from_dict(_state)

        def _parse_thread_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        thread_id = _parse_thread_id(d.pop("thread_id", OMIT))

        observer_continuation = cls(
            run_id=run_id,
            state=state,
            thread_id=thread_id,
        )

        return observer_continuation
