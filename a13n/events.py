"""Typed AG-UI observations shared by Thread, Run, and Session streams."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from .errors import UnexpectedResponseError

if TYPE_CHECKING:
    from .types import Citation


@dataclass(frozen=True, repr=False)
class AGUIEvent:
    type: str
    raw: dict[str, Any]

    @property
    def subagent_run_id(self) -> str | None:
        return self.raw.get("subagentRunId")


@dataclass(frozen=True, repr=False)
class UnknownEvent(AGUIEvent):
    """An event type the SDK does not yet interpret; raw fields are retained."""


@dataclass(frozen=True, repr=False)
class TextMessageStart(AGUIEvent):
    message_id: str
    role: str


@dataclass(frozen=True, repr=False)
class TextMessageContent(AGUIEvent):
    message_id: str
    delta: str


@dataclass(frozen=True, repr=False)
class TextMessageEnd(AGUIEvent):
    message_id: str


@dataclass(frozen=True, repr=False)
class ToolCallEvent(AGUIEvent):
    tool_call_id: str
    tool_call_name: str | None
    delta: str | None


@dataclass(frozen=True, repr=False)
class CustomEvent(AGUIEvent):
    name: str
    value: Any


@dataclass(frozen=True, repr=False)
class TextCitationsEvent(CustomEvent):
    message_id: str
    citations: tuple[Citation, ...]
    replace: bool


@dataclass(frozen=True, repr=False)
class TextMessage:
    role: str
    text: str | None
    citations: tuple[Citation, ...]


@dataclass(frozen=True)
class ObservationGap:
    """Live data was lost; recover authoritative output from the Run or next snapshot."""

    reason: str


_KNOWN = {
    "RUN_STARTED",
    "RUN_FINISHED",
    "RUN_ERROR",
    "STEP_STARTED",
    "STEP_FINISHED",
    "STATE_SNAPSHOT",
    "STATE_DELTA",
    "MESSAGES_SNAPSHOT",
    "RAW",
    "ACTIVITY_SNAPSHOT",
    "ACTIVITY_DELTA",
    "REASONING_START",
    "REASONING_CONTENT",
    "REASONING_END",
    "REASONING_MESSAGE_START",
    "REASONING_MESSAGE_CONTENT",
    "REASONING_MESSAGE_END",
    "REASONING_ENCRYPTED_VALUE",
    "SUBAGENT_STARTED",
    "SUBAGENT_FINISHED",
    "SUBAGENT_ERROR",
}


def parse_event(raw: dict[str, Any]) -> AGUIEvent:
    kind = raw.get("type", "")
    try:
        match kind:
            case "TEXT_MESSAGE_START":
                return TextMessageStart(kind, raw, raw["messageId"], raw["role"])
            case "TEXT_MESSAGE_CONTENT":
                return TextMessageContent(kind, raw, raw["messageId"], raw["delta"])
            case "TEXT_MESSAGE_END":
                return TextMessageEnd(kind, raw, raw["messageId"])
            case "TOOL_CALL_START" | "TOOL_CALL_ARGS" | "TOOL_CALL_END" | "TOOL_CALL_RESULT":
                return ToolCallEvent(kind, raw, raw["toolCallId"], raw.get("toolCallName"), raw.get("delta"))
            case "CUSTOM":
                name = raw["name"]
                value = raw.get("value")
                if name == "a13n.text_citations":
                    from .types import Citation

                    if not isinstance(value, dict):
                        raise ValueError
                    event = value["event"]
                    return TextCitationsEvent(
                        kind,
                        raw,
                        name,
                        value,
                        event["message_id"],
                        tuple(Citation.model_validate(v) for v in event["citations"]),
                        event.get("replace", False),
                    )
                return CustomEvent(kind, raw, name, value)
            case _:
                return AGUIEvent(kind, raw) if kind in _KNOWN else UnknownEvent(kind, raw)
    except (ValueError, TypeError, KeyError, AttributeError):
        raise UnexpectedResponseError("Malformed AG-UI event") from None


class FragmentAssembler:
    """Reassemble the Stream Protocol's ordered, interleavable custom fragments."""

    def __init__(self) -> None:
        self._pending: dict[str, tuple[int, list[str]]] = {}
        self._budget = 0

    def clear(self) -> None:
        self._pending.clear()
        self._budget = 0

    def push(self, raw: dict[str, Any]) -> AGUIEvent | ObservationGap | None:
        if raw.get("type") != "CUSTOM" or raw.get("name") != "a13n.stream.fragment":
            return parse_event(raw)
        try:
            frag = raw["value"]["event"]
            key, index, count, data = (frag[k] for k in ("id", "index", "count", "data"))
            if (
                not isinstance(key, str)
                or not isinstance(data, str)
                or not (type(index) is int and type(count) is int and 0 <= index < count)
            ):
                raise ValueError
            if key not in self._pending:
                if index or len(self._pending) >= 8:
                    raise ValueError
                self._pending[key] = (count, [])
            expected, parts = self._pending[key]
            if index != len(parts) or count != expected:
                raise ValueError
            self._budget += len(data.encode("utf-8"))
            if self._budget > 64 * 1024 * 1024:
                raise ValueError
            parts.append(data)
            if len(parts) != count:
                return None
            del self._pending[key]
            joined = "".join(parts)
            self._budget -= len(joined.encode("utf-8"))
            event = json.loads(joined)
            if event.get("type") != "CUSTOM" or event.get("name") == "a13n.stream.fragment":
                raise ValueError
            return parse_event(event)
        except (ValueError, TypeError, KeyError, AttributeError, UnexpectedResponseError):
            self.clear()
            return ObservationGap("invalid_fragment")

    def finish(self) -> ObservationGap | None:
        if not self._pending:
            return None
        self.clear()
        return ObservationGap("incomplete_fragments")
