"""Conversation and interaction helpers over the generated resources."""

from __future__ import annotations

import asyncio
import inspect
from collections.abc import Callable, Mapping, Sequence
from io import BytesIO
from pathlib import Path
from typing import TYPE_CHECKING, Any, Literal, cast
from uuid import uuid4

from . import types as wire
from ._resources import Resource
from .errors import APIError, APITimeoutError, InboxEntryError, UnexpectedResponseError
from .generated.types import OMIT, File, Omit

if TYPE_CHECKING:
    from .generated.resources import RunsRunId, ThreadsThreadIdInboxEntryId
    from .realtime import RealtimeConnection
    from .streaming import RunStream

type Input = str | Sequence[str | wire.TextPart | wire.AssetPart | wire.UrlPart | wire.JsonPart | wire.Asset]
type Answer = wire.Approve | wire.Deny | wire.Returned | wire.Failed
Delivery = Literal["steer", "next_run"]
_SEALED = {"waiting", "completed", "failed", "cancelled"}
_MIME = {
    ".txt": "text/plain",
    ".md": "text/markdown",
    ".csv": "text/csv",
    ".json": "application/json",
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
    ".mp4": "video/mp4",
    ".zip": "application/zip",
}


def _message_input(value: Input) -> wire.MessagePayload:
    items = []
    for part in [value] if isinstance(value, str) else value:
        if isinstance(part, str):
            part = wire.TextPart(text=part)
        if isinstance(part, wire.Asset):
            part = wire.AssetPart(asset_id=part.id)
        items.append(part)
    return wire.MessagePayload(content=items)


class AgentMethods(Resource):
    async def submit(
        self,
        input: Input,
        *,
        thread: str | None = None,
        fork: str | None = None,
        delivery: Delivery = "steer",
        idempotency_key: str | None = None,
        options: wire.RunOptionsInput | Omit = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
    ) -> ThreadsThreadIdInboxEntryId:
        """Submit durable input and return its inbox handle without waiting for a Run."""
        if thread is not None and fork is not None:
            raise ValueError("Choose either thread or fork")
        agent_id = self._bindings["agent_id"]
        key = idempotency_key if idempotency_key is not None else uuid4().hex
        content = _message_input(input)
        target_delivery = wire.Delivery(delivery)
        if thread is not None:
            receipt = await self._client.threads(thread).inbox.create(
                body=wire.Message(
                    agent_id=agent_id,
                    input_=content,
                    options=options,
                    delivery=target_delivery,
                    agent_revision_id=agent_revision_id,
                ),
                idempotency_key=key,
            )
        elif fork is not None:
            receipt = await self._client.runs(fork).fork(
                body=wire.Fork(
                    agent_id=agent_id,
                    input_=content,
                    options=options,
                    delivery=target_delivery,
                    agent_revision_id=agent_revision_id,
                ),
                idempotency_key=key,
            )
        else:
            receipt = await self._client.threads.create(
                body=wire.NewThread(
                    agent_id=agent_id,
                    input_=content,
                    options=options,
                    delivery=target_delivery,
                    agent_revision_id=agent_revision_id,
                ),
                idempotency_key=key,
            )
        if receipt.entry.thread_id != receipt.thread.id or (thread is not None and receipt.thread.id != thread):
            raise UnexpectedResponseError("Submitted inbox entry belongs to a different Thread")
        return self._client.threads(receipt.thread.id).inbox(receipt.entry.id)

    async def run(
        self,
        input: Input,
        *,
        thread: str | None = None,
        fork: str | None = None,
        delivery: Delivery = "steer",
        idempotency_key: str | None = None,
        options: wire.RunOptionsInput | Omit = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        timeout: float = 300,
        poll_interval: float = 0.5,
    ) -> wire.Run:
        entry = await self.submit(
            input,
            thread=thread,
            fork=fork,
            delivery=delivery,
            idempotency_key=idempotency_key,
            options=options,
            agent_revision_id=agent_revision_id,
        )
        return await entry.wait(timeout=timeout, poll_interval=poll_interval)

    def stream(
        self,
        input: Input,
        *,
        thread: str | None = None,
        fork: str | None = None,
        delivery: Delivery = "steer",
        idempotency_key: str | None = None,
        options: wire.RunOptionsInput | Omit = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        timeout: float = 300,
        poll_interval: float = 0.5,
    ) -> RunStream:
        from .streaming import RunStream

        async def submit():
            return await self.submit(
                input,
                thread=thread,
                fork=fork,
                delivery=delivery,
                idempotency_key=idempotency_key,
                options=options,
                agent_revision_id=agent_revision_id,
            )

        return RunStream(submit, timeout=timeout, poll_interval=poll_interval)

    def chat(self, *, thread: str | None = None) -> Chat:
        return Chat(self, thread)

    async def run_tools(
        self,
        input: Input,
        *,
        tools: Mapping[str, Callable[..., Any]],
        on_approval: Callable[[wire.PendingCall], Any] | None = None,
        max_rounds: int = 10,
        on_step: Callable[[wire.Run], Any] | None = None,
        **options: Any,
    ) -> wire.Run:
        run = await self.run(input, **options)
        for round_number in range(max_rounds + 1):
            if on_step is not None:
                await _resolve(on_step(run))
            if run.status != "waiting" or round_number == max_rounds:
                break
            approvals, calls = run.pending_approvals, run.pending_calls
            if (not approvals and not calls) or (approvals and on_approval is None):
                break
            if any(call.tool_name not in tools for call in calls):
                break
            answers: dict[str, Any] = {}
            if on_approval is not None:
                for approval in approvals:
                    answers[approval.tool_call_id] = await _resolve(on_approval(approval))
            for call in calls:
                try:
                    value = await _resolve(tools[call.tool_name](**call.arguments.to_dict()))
                except Exception as exc:
                    answers[call.tool_call_id] = wire.Failed(str(exc))
                else:
                    answers[call.tool_call_id] = wire.Returned(value)
            successor = await self._client.runs(run.id).resume(answers)
            run = await successor.result(
                timeout=options.get("timeout", 300), poll_interval=options.get("poll_interval", 0.5)
            )
        return run


async def _resolve(value: Any) -> Any:
    return await value if inspect.isawaitable(value) else value


class Chat:
    """A local conversation binding. Submit one turn at a time."""

    def __init__(self, agent: AgentMethods, thread: str | None) -> None:
        self._agent = agent
        self.thread_id = thread

    async def submit(self, input: Input, **options: Any) -> ThreadsThreadIdInboxEntryId:
        entry = await self._agent.submit(input, thread=self.thread_id, **options)
        self.thread_id = entry.thread_id
        return entry

    async def run(self, input: Input, *, timeout: float = 300, poll_interval: float = 0.5, **options: Any) -> wire.Run:
        entry = await self.submit(input, **options)
        return await entry.wait(timeout=timeout, poll_interval=poll_interval)

    def stream(self, input: Input, *, timeout: float = 300, poll_interval: float = 0.5, **options: Any) -> RunStream:
        from .streaming import RunStream

        return RunStream(lambda: self.submit(input, **options), timeout=timeout, poll_interval=poll_interval)


class RunMethods(Resource):
    @property
    def id(self) -> str:
        return self._bindings["run_id"]

    async def _get_run(self) -> wire.Run:
        value = await cast("RunsRunId", self).get()
        if not isinstance(value, wire.Run) or value.id != self.id:
            raise UnexpectedResponseError("Expected a detailed view of the requested Run")
        return value

    async def result(self, *, timeout: float = 300, poll_interval: float = 0.5) -> wire.Run:
        try:
            async with asyncio.timeout(timeout):
                while True:
                    run = await self._get_run()
                    if run.status in _SEALED:
                        return run
                    await asyncio.sleep(poll_interval)
        except TimeoutError as exc:
            raise APITimeoutError(f"Run {self.id} did not settle before the deadline") from exc

    async def resume(
        self,
        answers: Mapping[str, Answer],
        *,
        input: Input | Omit | None = OMIT,
        idempotency_key: str | None = None,
    ) -> RunsRunId:
        """Resolve blocking approvals and client calls and return the successor handle."""
        approvals, calls = {}, {}
        for call_id, answer in answers.items():
            if isinstance(answer, (wire.Approve, wire.Deny)):
                approvals[call_id] = answer.to_dict()
            elif isinstance(answer, (wire.Returned, wire.Failed)):
                calls[call_id] = answer.to_dict()
            else:
                raise TypeError("Expected Approve, Deny, Returned or Failed")
        body = wire.Resume(
            approvals=wire.ResumeApprovals.from_dict(approvals),
            calls=wire.ResumeCalls.from_dict(calls),
            input_=input if input is None or isinstance(input, Omit) else _message_input(input),
        )
        key = idempotency_key if idempotency_key is not None else uuid4().hex
        successor = await cast("RunsRunId", self)._resume_wire(body=body, idempotency_key=key)
        if successor.id == self.id:
            raise UnexpectedResponseError("Resume did not return a successor Run")
        return self._client.runs(successor.id)

    def stream(self, *, timeout: float = 300, poll_interval: float = 0.5) -> RunStream:
        from .streaming import RunStream

        return RunStream(None, known_run=cast("RunsRunId", self), timeout=timeout, poll_interval=poll_interval)


class InboxMethods(Resource):
    @property
    def id(self) -> str:
        return self._bindings["entry_id"]

    @property
    def thread_id(self) -> str:
        return self._bindings["thread_id"]

    async def _incorporated_run(self, poll_interval: float) -> RunsRunId:
        while True:
            entry = await cast("ThreadsThreadIdInboxEntryId", self).get(view=wire.ReadView.DETAILED)
            if not isinstance(entry, wire.InboxEntry) or entry.thread_id != self.thread_id or entry.id != self.id:
                raise UnexpectedResponseError("Expected the requested Inbox entry")
            if isinstance(entry.blocked_by_run_id, str):
                raise InboxEntryError(entry)
            run_id = entry.assigned_run_id
            if entry.status == "consumed":
                if not run_id:
                    raise UnexpectedResponseError("Consumed Inbox entry did not identify its Run")
                return self._client.runs(run_id)
            if entry.status in {"failed", "withdrawn"}:
                observed = None
                if run_id:
                    try:
                        observed = await self._client.runs(run_id)._get_run()
                    except APIError:
                        pass
                raise InboxEntryError(entry, observed)
            await asyncio.sleep(poll_interval)

    async def wait(self, *, timeout: float = 300, poll_interval: float = 0.5) -> wire.Run:
        try:
            async with asyncio.timeout(timeout):
                run = await self._incorporated_run(poll_interval)
                return await run.result(timeout=timeout, poll_interval=poll_interval)
        except TimeoutError as exc:
            raise APITimeoutError(f"Inbox entry {self.id} did not settle before the deadline") from exc


class ExecutionMethods(Resource):
    async def succeed(self, value: Any) -> wire.ExecutionView:
        return await self._execution().respond(body=wire.SuccessfulResponse(value=value))

    async def fail(self, message: str) -> wire.ExecutionView:
        return await self._execution().respond(body=wire.FailedResponse(error=message))

    def _execution(self):
        return self._client.threads(self._bindings["thread_id"]).tool_executions(self._bindings["execution_id"])


class McpMethods(Resource):
    async def accept(self, content: Mapping[str, Any]) -> None:
        await self._respond("accept", content)

    async def decline(self) -> None:
        await self._respond("decline")

    async def cancel(self) -> None:
        await self._respond("cancel")

    async def _respond(self, action: str, content: Mapping[str, Any] | None = None) -> None:
        request = self._client.runs(self._bindings["run_id"]).mcp_inputs(self._bindings["request_id"])
        await request.respond(
            body=wire.McpInputResponse(
                action=wire.McpInputResponseAction(action),
                content=wire.McpInputResponseContentType0.from_dict(dict(content)) if content is not None else OMIT,
            )
        )


class AssetMethods(Resource):
    async def upload(
        self,
        path_or_bytes: str | Path | bytes,
        *,
        filename: str | None = None,
        content_type: str | None = None,
        idempotency_key: str | None = None,
    ) -> wire.Asset:
        if isinstance(path_or_bytes, bytes):
            data = path_or_bytes
            name = filename or "upload.bin"
        else:
            path = Path(path_or_bytes)
            data = await asyncio.to_thread(path.read_bytes)
            name = filename or path.name
        media = content_type or _MIME.get(Path(name).suffix.lower(), "application/octet-stream")
        key = idempotency_key if idempotency_key is not None else uuid4().hex
        upload = await self._client.assets.uploads.create(
            body=wire.UploadCreate(file=File(BytesIO(data), name, media)),
            idempotency_key=f"{key}:upload",
        )
        return await self._client.assets.create(body=wire.AssetCreate(upload_id=upload.upload_id, name=name))


class RealtimeMethods(Resource):
    def connect(self, ticket: wire.RealtimeSessionTicket) -> RealtimeConnection:
        from .realtime import RealtimeConnection

        return RealtimeConnection(self._client, ticket)
