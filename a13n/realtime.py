"""Realtime session WebSocket protocol for PCM16LE and typed control frames."""

from __future__ import annotations

import json
import logging
from collections.abc import AsyncIterator, Sequence
from dataclasses import dataclass
from functools import cache
from importlib.resources import files
from typing import TYPE_CHECKING, Any, Literal

import httpx
from jsonschema import Draft202012Validator, ValidationError
from websockets.asyncio.client import ClientConnection, connect
from websockets.exceptions import ConnectionClosed, WebSocketException
from websockets.typing import Subprotocol

from .errors import APIConnectionError, UnexpectedResponseError
from .generated.models.desktop_overlay_snapshot import DesktopOverlaySnapshot

if TYPE_CHECKING:
    from .client import Client
    from .types import RealtimeSessionTicket, Run


@cache
def _server_frames() -> dict[str, Draft202012Validator]:
    schema = json.loads(files("a13n.generated").joinpath("realtime-stream.schema.json").read_bytes())
    return {
        kind: Draft202012Validator({**frame, "$defs": schema["$defs"]})
        for kind, frame in schema["server_frames"].items()
    }


@dataclass(frozen=True)
class PCMFrame:
    pcm: bytes
    offset: int


@dataclass(frozen=True, repr=False)
class ControlFrame:
    type: str
    raw: dict[str, Any]


@dataclass(frozen=True, repr=False)
class AcceptedFrame(ControlFrame):
    run_id: str
    thread_id: str
    session_id: str


@dataclass(frozen=True, repr=False)
class SealedFrame(ControlFrame):
    run_id: str
    status: str
    reason: str | None


@dataclass(frozen=True, repr=False)
class ErrorFrame(ControlFrame):
    code: str
    message: str


@dataclass(frozen=True, repr=False)
class PlaybackPositionFrame(ControlFrame):
    offset: int


@dataclass(frozen=True, repr=False)
class DesktopOverlayFrame(ControlFrame):
    type: Literal["desktop_overlay"]
    snapshot: DesktopOverlaySnapshot


# Unknown JSON frame types continue to surface as a plain ControlFrame.
type RealtimeEvent = PCMFrame | ControlFrame


class _Connect(connect):
    def process_redirect(self, exc: Exception) -> Exception | str:
        # The ticket is a credential in a subprotocol header. Keep it on the
        # origin which issued it, even when that origin responds with 3xx.
        return exc


_WIRE_LOG = logging.Logger("a13n.realtime.websocket")
_WIRE_LOG.disabled = True


class RealtimeConnection:
    def __init__(self, client: Client, ticket: RealtimeSessionTicket) -> None:
        self._client = client
        self._ticket = ticket
        self._ws: ClientConnection | None = None
        self._sealed: SealedFrame | None = None
        self._offset = 0
        self._used = False
        self._eof = False

    @property
    def run_id(self) -> str:
        return self._ticket.run_id

    @property
    def audio_input_hz(self) -> int:
        return self._ticket.audio_input_hz

    @property
    def audio_output_hz(self) -> int:
        return self._ticket.audio_output_hz

    async def __aenter__(self) -> RealtimeConnection:
        if self._used:
            raise RuntimeError("A realtime ticket is single-use")
        path = self._ticket.websocket_path
        if not path.startswith("/") or path.startswith("//"):
            raise UnexpectedResponseError("Expected an origin-relative realtime WebSocket path")
        url = httpx.URL(self._client._origin).join(path)
        url = url.copy_with(scheme="wss" if url.scheme == "https" else "ws")
        options: dict[str, Any] = {"ssl": self._client._verify} if url.scheme == "wss" else {}
        self._used = True
        try:
            self._ws = await _Connect(
                str(url),
                subprotocols=[Subprotocol("a13n.realtime.v1"), Subprotocol(self._ticket.ticket)],
                proxy=None,
                open_timeout=self._client._timeout,
                logger=_WIRE_LOG,
                **options,
            )
        except (OSError, TimeoutError, WebSocketException):
            raise APIConnectionError("Could not connect to the realtime session; request a fresh ticket") from None
        if self._ws.subprotocol != "a13n.realtime.v1":
            await self.aclose()
            raise UnexpectedResponseError("Service did not negotiate a13n.realtime.v1")
        return self

    async def __aexit__(self, *_args: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if self._ws is not None:
            await self._ws.close()
            self._ws = None

    async def _send(self, value: bytes | dict[str, Any]) -> None:
        if self._ws is None:
            raise RuntimeError("Enter the realtime connection before sending")
        try:
            await self._ws.send(value if isinstance(value, bytes) else json.dumps(value, separators=(",", ":")))
        except ConnectionClosed:
            raise APIConnectionError(
                "Realtime connection closed while sending; check the Run before retrying"
            ) from None

    async def send_audio(self, pcm: bytes) -> None:
        await self._send(pcm)

    async def commit_audio(self) -> None:
        await self._send({"type": "audio_commit"})

    async def interrupt(self, played_bytes: int) -> None:
        await self._send({"type": "interrupt", "played_bytes": played_bytes})

    async def input(self, text: str = "", asset_ids: Sequence[str] = (), *, respond: bool = True) -> None:
        await self._send({"type": "input", "text": text, "asset_ids": list(asset_ids), "respond": respond})

    async def stop(self) -> None:
        await self._send({"type": "stop"})

    async def __aiter__(self) -> AsyncIterator[RealtimeEvent]:
        if self._ws is None:
            raise RuntimeError("Enter the realtime connection before reading")
        while not self._eof:
            try:
                frame = await self._ws.recv()
            except ConnectionClosed:
                self._eof = True
                return
            if isinstance(frame, bytes):
                yield PCMFrame(frame, self._offset)
                self._offset += len(frame)
                continue
            parsed = self._parse(frame)
            yield parsed
            if isinstance(parsed, SealedFrame):
                return

    def _parse(self, frame: str) -> ControlFrame:
        try:
            raw = json.loads(frame)
            kind = raw["type"]
            if not isinstance(kind, str):
                raise ValueError
            if validator := _server_frames().get(kind):
                validator.validate(raw)
            if kind == "accepted":
                return AcceptedFrame(kind, raw, raw["run_id"], raw["thread_id"], raw["session_id"])
            if kind == "sealed":
                self._sealed = SealedFrame(kind, raw, raw["run_id"], raw["status"], raw.get("reason"))
                self._eof = True
                return self._sealed
            if kind == "error":
                return ErrorFrame(kind, raw, raw["code"], raw["message"])
            if kind == "playback_position":
                self._offset = raw["offset"]
                return PlaybackPositionFrame(kind, raw, self._offset)
            if kind == "desktop_overlay":
                return DesktopOverlayFrame(kind, raw, DesktopOverlaySnapshot.from_dict(raw["snapshot"]))
            return ControlFrame(kind, raw)
        except (ValueError, KeyError, TypeError, ValidationError):
            raise UnexpectedResponseError("Malformed realtime control frame") from None

    async def result(self, *, timeout: float = 300, poll_interval: float = 0.5) -> Run:
        """Resolve the authoritative Run by HTTP, also when the seal frame is lost."""
        # Reading WS frames is optional. HTTP can observe a seal independently;
        # dropped sockets and unconsumed audio never make a result inaccessible.
        return await self._client.runs(self.run_id).result(timeout=timeout, poll_interval=poll_interval)
