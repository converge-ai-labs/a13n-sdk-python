"""Server-sent events, Thread frames, and finite Run observation."""

from __future__ import annotations

import asyncio
import codecs
import json
from collections.abc import AsyncGenerator, AsyncIterator, Awaitable, Callable
from contextlib import AbstractAsyncContextManager, aclosing
from dataclasses import dataclass
from functools import cache
from importlib.resources import files
from typing import TYPE_CHECKING, Any, Self, cast

import httpx
from jsonschema import Draft202012Validator, ValidationError

from ._resources import RawResponse, Resource
from .errors import APITimeoutError, UnexpectedResponseError
from .events import (
    AGUIEvent,
    FragmentAssembler,
    ObservationGap,
    TextMessageContent,
    TextMessageEnd,
    TextMessageStart,
)

if TYPE_CHECKING:
    from .generated.resources import RunsRunId, ThreadsThreadIdInboxEntryId
    from .types import ItemPatch, Run


async def _lines(response: httpx.Response, limit: int | None) -> AsyncGenerator[bytes]:
    pending = bytearray()
    skip_lf = False
    async with aclosing(cast("AsyncGenerator[bytes]", response.aiter_bytes())) as chunks:
        async for chunk in chunks:
            start = 0
            for index, byte in enumerate(chunk):
                if skip_lf:
                    skip_lf = False
                    if byte == 10:
                        start = index + 1
                        continue
                if byte not in (10, 13):
                    continue
                pending.extend(chunk[start:index])
                if limit is not None and len(pending) > limit:
                    raise UnexpectedResponseError("SSE line exceeds the configured bound")
                yield bytes(pending)
                pending.clear()
                start = index + 1
                skip_lf = byte == 13
            pending.extend(chunk[start:])
            if limit is not None and len(pending) > limit:
                raise UnexpectedResponseError("SSE line exceeds the configured bound")
        if pending:
            try:
                # Accept an incomplete trailing code point, but not invalid bytes.
                codecs.utf_8_decode(pending, "strict", False)
            except UnicodeError:
                raise UnexpectedResponseError("Invalid UTF-8 in SSE stream") from None
            raise UnexpectedResponseError("Stream ended with a truncated SSE line")


async def _events(response: httpx.Response, limit: int | None) -> AsyncGenerator[tuple[str, list[str], str | None]]:
    data: list[str] = []
    event_type = ""
    cursor: str | None = None
    size = 0
    first = True
    async with aclosing(_lines(response, limit)) as lines:
        async for raw in lines:
            try:
                line = raw.decode("utf-8")
            except UnicodeError:
                raise UnexpectedResponseError("Invalid UTF-8 in SSE stream") from None
            if first:
                line = line.removeprefix("\ufeff")
                first = False
            size += len(raw) + 1
            if limit is not None and size > limit:
                raise UnexpectedResponseError("SSE frame exceeds the configured bound")
            if not line:
                if data or event_type or cursor is not None:
                    yield event_type, data, cursor
                data, event_type, cursor, size = [], "", None, 0
                continue
            if line.startswith(":"):
                continue
            field, separator, value = line.partition(":")
            if separator and value.startswith(" "):
                value = value[1:]
            if field == "data":
                data.append(value)
            elif field == "event":
                event_type = value
            elif field == "id":
                cursor = value
        if data or event_type or cursor is not None:
            raise UnexpectedResponseError("Stream ended with a truncated SSE frame")


def _allow_response_additions(schema: dict[str, Any] | bool) -> None:
    """Open a copy of the v1 producer schema for additive response changes."""
    if isinstance(schema, bool):
        return
    if schema.get("additionalProperties") is False:
        del schema["additionalProperties"]
    # The SSE exports use const for discriminator tags; those remain strict.
    if schema.get("type") == "string" and "enum" in schema:
        del schema["enum"]
        schema["minLength"] = max(1, schema.get("minLength", 0))
    for key in ("$defs", "properties", "patternProperties"):
        for child in schema.get(key, {}).values():
            _allow_response_additions(child)
    for key in ("items", "additionalProperties", "propertyNames"):
        if key in schema:
            _allow_response_additions(schema[key])
    for key in ("anyOf", "oneOf", "allOf"):
        for child in schema.get(key, ()):
            _allow_response_additions(child)


@cache
def _validators(protocol: str) -> dict[str, Draft202012Validator]:
    schema = json.loads(files("a13n.generated").joinpath(f"{protocol}-stream.schema.json").read_bytes())
    definitions = schema["$defs"]
    for definition in definitions.values():
        _allow_response_additions(definition)
    for frame in schema["frames"].values():
        _allow_response_additions(frame)
    return {name: Draft202012Validator({**ref, "$defs": definitions}) for name, ref in schema["frames"].items()}


def _decode(protocol: str, event: str, data: list[str]) -> dict[str, Any] | None:
    validator = _validators(protocol).get(event)
    if validator is None:
        return None
    try:
        raw = json.loads("\n".join(data))
        validator.validate(raw)
        return raw
    except (ValueError, ValidationError):
        raise UnexpectedResponseError(f"Malformed {protocol} stream frame: {event}") from None


class SSEStream[Frame]:
    """One local HTTP connection with explicit context lifetime."""

    def __init__(self, resource: Resource, request: dict[str, Any]) -> None:
        self._resource = resource
        self._request = request
        self._context: AbstractAsyncContextManager[httpx.Response] | None = None
        self._frames: AsyncGenerator[Frame] | None = None
        self.response: RawResponse[None] | None = None

    async def __aenter__(self) -> Self:
        if self._context is not None:
            raise RuntimeError("Stream is already open")
        context = self._resource._client._stream(self._request, (200,), True)
        response = await context.__aenter__()
        self._context = context
        try:
            if response.headers.get("content-type", "").split(";", 1)[0] != "text/event-stream":
                raise UnexpectedResponseError("Expected text/event-stream")
            self._frames = self._read(response)
            self.response = RawResponse(response.status_code, response.headers, None, b"")
        except BaseException:
            await self.aclose()
            raise
        return self

    async def __aexit__(self, *_args: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        try:
            if self._frames is not None:
                await self._frames.aclose()
                self._frames = None
        finally:
            if self._context is not None:
                await self._context.__aexit__(None, None, None)
                self._context = None

    def __aiter__(self) -> Self:
        return self

    async def __anext__(self) -> Frame:
        if self._frames is None:
            raise RuntimeError("Enter the stream context before iterating")
        return await anext(self._frames)

    def _read(self, response: httpx.Response) -> AsyncGenerator[Frame]:
        raise NotImplementedError


@dataclass(frozen=True, repr=False)
class ThreadFrame:
    event_type: str
    data: dict[str, Any]
    cursor: str | None = None
    event: AGUIEvent | ObservationGap | None = None
    item: ItemPatch | None = None


class ThreadStream(SSEStream[ThreadFrame]):
    """Thread SSE frames, including the server's resume cursors and reset signals."""

    async def _read(self, response: httpx.Response) -> AsyncGenerator[ThreadFrame]:
        from .types import ItemPatch

        fragments = FragmentAssembler()
        async with aclosing(_events(response, 1_048_576)) as events:
            async for kind, data, cursor in events:
                raw = _decode("thread", kind, data)
                if raw is None:
                    continue
                if kind in {"reset", "gap"}:
                    fragments.clear()
                event = fragments.push(raw["event"]) if kind == "delta" else None
                item = ItemPatch.from_dict(raw["item"]) if kind == "delta" and raw["item"] is not None else None
                yield ThreadFrame(kind, raw, cursor, event, item)
        if (gap := fragments.finish()) is not None:
            yield ThreadFrame("gap", {}, event=gap)


class RunStream:
    """An exact Run's typed live events and authoritative final result."""

    def __init__(
        self,
        submit: Callable[[], Awaitable[ThreadsThreadIdInboxEntryId]] | None,
        *,
        known_run: RunsRunId | None = None,
        timeout: float,
        poll_interval: float,
    ) -> None:
        self._submit = submit
        self._run = known_run
        self._timeout = timeout
        self._poll = poll_interval
        self._entry: ThreadsThreadIdInboxEntryId | None = None
        self._observed: Run | None = None
        self._thread_stream: ThreadStream | None = None
        self._events: AsyncGenerator[AGUIEvent | ObservationGap] | None = None
        self._lock = asyncio.Lock()
        self._closed = False

    @property
    def thread_id(self) -> str | None:
        return self._entry.thread_id if self._entry else self._observed.thread_id if self._observed else None

    async def _submission(self) -> None:
        if self._submit is not None and self._entry is None:
            self._entry = await self._submit()

    async def _bind_run(self) -> RunsRunId:
        async with self._lock:
            await self._submission()
            if self._run is None:
                assert self._entry is not None
                try:
                    async with asyncio.timeout(self._timeout):
                        self._run = await self._entry._incorporated_run(self._poll)
                except TimeoutError as exc:
                    raise APITimeoutError("Inbox entry was not consumed before the deadline") from exc
            return self._run

    async def _open_thread(self) -> ThreadStream:
        async with self._lock:
            if self._thread_stream is None:
                await self._submission()
                if self._entry is not None:
                    stream = self._entry._client.threads(self._entry.thread_id).stream()
                else:
                    assert self._run is not None
                    run = await self._run._get_run()
                    stream = self._run._client.threads(run.thread_id).stream()
                self._thread_stream = await stream.__aenter__()
            return self._thread_stream

    async def __aenter__(self) -> Self:
        if self._closed:
            raise RuntimeError("Run stream is closed")
        if self._submit is not None:
            # The Thread feed can stop delivering a Run as soon as it seals.
            # Attach with the receipt's Thread ID before waiting to bind a Run ID.
            await self._open_thread()
        return self

    async def __aexit__(self, *_args: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        self._closed = True
        try:
            if self._events is not None:
                await self._events.aclose()
        finally:
            if self._thread_stream is not None:
                await self._thread_stream.aclose()

    async def result(self, *, timeout: float | None = None, poll_interval: float | None = None) -> Run:
        if self._observed is None:
            handle = await self._bind_run()
            self._observed = await handle.result(
                timeout=self._timeout if timeout is None else timeout,
                poll_interval=self._poll if poll_interval is None else poll_interval,
            )
        return self._observed

    def __aiter__(self) -> AsyncIterator[AGUIEvent | ObservationGap]:
        if self._closed:
            raise RuntimeError("Run stream is closed")
        if self._events is None:
            self._events = self._observe()
        return self._events

    @staticmethod
    def _event_for_run(frame: ThreadFrame, run_id: str) -> AGUIEvent | ObservationGap | None:
        if isinstance(frame.event, ObservationGap) and not frame.data:
            return frame.event
        if frame.data.get("run_id") != run_id:
            return None
        if frame.event_type in {"reset", "gap"}:
            return ObservationGap(frame.event_type)
        return frame.event

    async def _observe(self) -> AsyncGenerator[AGUIEvent | ObservationGap]:
        stream = await self._open_thread()
        read: asyncio.Task[ThreadFrame] | None = asyncio.create_task(anext(stream))
        binding = asyncio.create_task(self._bind_run())
        final: asyncio.Task[Run] | None = None
        try:
            buffered = []
            # Pull early output while the inbox entry is still provisional.
            # Bound the local buffer and let the HTTP connection exert backpressure.
            while read is not None and not binding.done() and len(buffered) < 64:
                await asyncio.wait((read, binding), return_when=asyncio.FIRST_COMPLETED)
                if not read.done():
                    break
                try:
                    buffered.append(read.result())
                except StopAsyncIteration:
                    read = None
                else:
                    read = asyncio.create_task(anext(stream))

            handle = await binding
            final = asyncio.create_task(self.result())
            for frame in buffered:
                if (event := self._event_for_run(frame, handle.id)) is not None:
                    yield event

            while read is not None:
                if not final.done():
                    await asyncio.wait((read, final), return_when=asyncio.FIRST_COMPLETED)
                if final.done():
                    final.result()
                    # Consume already available replay without waiting forever
                    # for an otherwise idle, long-lived Thread stream.
                    if not (await asyncio.wait((read,), timeout=0.1))[0]:
                        break
                try:
                    frame = read.result()
                except StopAsyncIteration:
                    break
                if (event := self._event_for_run(frame, handle.id)) is not None:
                    yield event
                read = asyncio.create_task(anext(stream))
        finally:
            outstanding: list[asyncio.Task[Any]] = [task for task in (binding, final, read) if task is not None]
            for task in outstanding:
                if not task.done():
                    task.cancel()
            await asyncio.gather(*outstanding, return_exceptions=True)
            await stream.aclose()

    @property
    def text_stream(self) -> AsyncIterator[str]:
        """A preview of root assistant text. Use result() for authoritative output."""
        return self._text()

    async def _text(self) -> AsyncIterator[str]:
        visible: set[str] = set()
        async for event in self:
            if isinstance(event, ObservationGap):
                visible.clear()
                continue
            metadata = event.raw.get("metadata")
            if event.subagent_run_id or (isinstance(metadata, dict) and metadata.get("display") is False):
                continue
            if isinstance(event, TextMessageStart) and event.role == "assistant":
                visible.add(event.message_id)
            elif isinstance(event, TextMessageEnd):
                visible.discard(event.message_id)
            elif isinstance(event, TextMessageContent) and event.message_id in visible:
                yield event.delta
