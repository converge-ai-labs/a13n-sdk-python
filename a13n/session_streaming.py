"""Session snapshot and live frames. Reconnect starts a fresh snapshot."""

from __future__ import annotations

from collections.abc import AsyncGenerator
from contextlib import aclosing
from dataclasses import dataclass, field
from typing import Any, Literal

import httpx

from .errors import UnexpectedResponseError
from .events import AGUIEvent, FragmentAssembler, ObservationGap, TextMessage
from .generated.models import (
    AppReady,
    Delta,
    Gap,
    OccurrenceEvent,
    PendingInteractions,
    RunSnapshot,
    ScheduleEvent,
    ThreadState,
)
from .streaming import SSEStream, _decode, _events


@dataclass(frozen=True, repr=False)
class SessionThreadFrame:
    data: ThreadState
    event_type: Literal["thread"] = field(default="thread", init=False)


@dataclass(frozen=True, repr=False)
class SessionItemsFrame:
    data: RunSnapshot
    event_type: Literal["items"] = field(default="items", init=False)

    @property
    def text_messages(self) -> tuple[TextMessage, ...]:
        messages = []
        from .types import Citation

        for item in self.data.items:
            if item.kind == "text_message":
                content = item.content.to_dict()
                messages.append(
                    TextMessage(
                        content["role"],
                        content.get("text"),
                        tuple(Citation.model_validate(citation) for citation in content.get("citations", [])),
                    )
                )
        return tuple(messages)


@dataclass(frozen=True, repr=False)
class SessionDeltaFrame:
    data: Delta
    event: AGUIEvent
    event_type: Literal["delta"] = field(default="delta", init=False)


@dataclass(frozen=True, repr=False)
class SessionGapFrame:
    data: Gap
    event_type: Literal["gap"] = field(default="gap", init=False)


@dataclass(frozen=True, repr=False)
class SessionScheduleFrame:
    data: ScheduleEvent
    event_type: Literal["schedule"] = field(default="schedule", init=False)


@dataclass(frozen=True, repr=False)
class SessionOccurrenceFrame:
    data: OccurrenceEvent
    event_type: Literal["occurrence"] = field(default="occurrence", init=False)


@dataclass(frozen=True, repr=False)
class SessionAppReadyFrame:
    data: AppReady
    event_type: Literal["app_ready"] = field(default="app_ready", init=False)


@dataclass(frozen=True, repr=False)
class SessionInteractionsFrame:
    data: PendingInteractions
    event_type: Literal["interactions"] = field(default="interactions", init=False)


SessionFrame = (
    SessionThreadFrame
    | SessionItemsFrame
    | SessionDeltaFrame
    | SessionGapFrame
    | SessionScheduleFrame
    | SessionOccurrenceFrame
    | SessionAppReadyFrame
    | SessionInteractionsFrame
)


@dataclass(frozen=True)
class SessionSnapshotReset:
    """Discard the previous local snapshot before applying new frames."""


class SessionStream(SSEStream[SessionFrame | ObservationGap | SessionSnapshotReset]):
    _reset = False

    def reconnect(self) -> SessionStream:
        """Open a new connection whose first event marks a fresh snapshot."""
        stream = SessionStream(self._resource, self._request)
        stream._reset = True
        return stream

    async def _read(
        self, response: httpx.Response
    ) -> AsyncGenerator[SessionFrame | ObservationGap | SessionSnapshotReset]:
        fragments = FragmentAssembler()
        if self._reset:
            yield SessionSnapshotReset()
        async with aclosing(_events(response, None)) as events:
            async for name, data, cursor in events:
                raw = _decode("session", name, data)
                if raw is None:
                    continue
                if cursor is not None:
                    raise UnexpectedResponseError("Session snapshot frames do not carry resume cursors")
                if name == "delta":
                    event = fragments.push(raw["event"])
                    if isinstance(event, AGUIEvent):
                        # Expose the full reconstructed event on both views.
                        yield SessionDeltaFrame(Delta.from_dict({**raw, "event": event.raw}), event)
                    elif event is not None:
                        yield event
                else:
                    if name in {"gap", "items"}:
                        fragments.clear()
                    yield _snapshot_frame(name, raw)
        if (gap := fragments.finish()) is not None:
            yield gap


def _snapshot_frame(name: str, raw: dict[str, Any]) -> SessionFrame:
    match name:
        case "thread":
            return SessionThreadFrame(ThreadState.from_dict(raw))
        case "items":
            return SessionItemsFrame(RunSnapshot.from_dict(raw))
        case "schedule":
            return SessionScheduleFrame(ScheduleEvent.from_dict(raw))
        case "occurrence":
            return SessionOccurrenceFrame(OccurrenceEvent.from_dict(raw))
        case "app_ready":
            return SessionAppReadyFrame(AppReady.from_dict(raw))
        case "interactions":
            return SessionInteractionsFrame(PendingInteractions.from_dict(raw))
        case "gap":
            return SessionGapFrame(Gap.from_dict(raw))
        case _:
            raise AssertionError(name)
