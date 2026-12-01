import asyncio
import json
from dataclasses import dataclass

import httpx
import pytest
from pydantic import BaseModel

from a13n import Approve, Client, ConflictError, Deny, Failed, InboxEntryError, Returned
from a13n import types as wire

NOW = "2026-09-24T00:00:00Z"


def text_input(text: str) -> wire.MessagePayload:
    return wire.MessagePayload(content=[wire.TextPart(type_="text", text=text)])


def thread_view(thread_id: str = "thr_1", workspace_id: str = "ws_1") -> dict:
    return {
        "archived_at": None,
        "created_at": NOW,
        "current_run_id": None,
        "id": thread_id,
        "labels": {},
        "last_run_id": None,
        "mcp_headers": {},
        "origin": "new",
        "origin_run_id": None,
        "origin_thread_id": None,
        "origin_tool_call_id": None,
        "session_id": "ses_1",
        "subagent": None,
        "updated_at": NOW,
        "version": 1,
        "workspace_id": workspace_id,
    }


def entry_view(thread_id: str = "thr_1", status: str = "pending") -> dict:
    return {
        "agent_id": "agt_1",
        "agent_revision_id": None,
        "assigned_run_id": None,
        "child_run_id": None,
        "created_at": NOW,
        "delivery": "next_run",
        "failure": None,
        "finished_at": None,
        "id": "ent_1",
        "incorporated_checkpoint_seq": None,
        "kind": "message",
        "options": {},
        "origin_run_id": None,
        "input": {"content": [{"type": "text", "text": "Hello"}]},
        "position": 1,
        "principal_id": "usr_1",
        "status": status,
        "thread_id": thread_id,
    }


def run_view(run_id: str = "run_1", thread_id: str = "thr_1", status: str = "accepted") -> dict:
    return {
        "agent_id": "agt_1",
        "agent_revision_id": "rev_1",
        "attempts": 0,
        "cancel_requested_at": None,
        "created_at": NOW,
        "current_attempt_id": None,
        "environment_mounts": [],
        "memory_mounts": [],
        "failure": None,
        "id": run_id,
        "labels": {},
        "lineage": "root",
        "max_attempts": 3,
        "options": {},
        "output": None,
        "parent_run_id": None,
        "pending": None,
        "principal_id": "usr_1",
        "resume": None,
        "resumed_by_id": None,
        "revision_selection": "default",
        "sealed_at": NOW if status in {"waiting", "completed", "failed", "cancelled"} else None,
        "session_id": "ses_1",
        "source_entry_id": "ent_1",
        "started_at": None,
        "status": status,
        "thread_id": thread_id,
        "trigger": "input",
        "updated_at": NOW,
        "usage_at_seal": None,
        "version": 1,
        "wait_reason": None,
        "workspace_id": "ws_1",
    }


def submitted(run: bool = True) -> dict:
    return {"thread": thread_view(), "entry": entry_view(), "run": run_view() if run else None}


def test_submit_run_chat_and_recover_consumed_entry() -> None:
    async def scenario():
        requests = []
        jobs = []

        def handle(req):
            requests.append(req)
            if req.method == "POST":
                jobs.append(json.loads(req.content))
                return httpx.Response(201, json=submitted())
            if req.url.path.endswith("/inbox/ent_1"):
                result = entry_view(status="pending" if len(requests) == 2 else "consumed")
                result["assigned_run_id"] = "run_1"
                return httpx.Response(200, json=result)
            return httpx.Response(200, json={**run_view(status="completed"), "output": {"answer": 42}})

        async with Client("https://service.example", "key", transport=httpx.MockTransport(handle)) as client:
            chat = client.agents("agt_1").chat()
            entry = await chat.submit("one", idempotency_key="turn-one")
            assert entry.id == "ent_1" and entry.thread_id == chat.thread_id == "thr_1"
            assert len(requests) == 1  # submit does not wait or bind a provisional Run
            final = await client.threads("thr_1").inbox(entry.id).wait(poll_interval=0)
            assert final.id == "run_1" and final.text is None

            @dataclass
            class Answer:
                answer: int

            class PydanticAnswer(BaseModel):
                answer: int

            assert final.output_as(Answer) == Answer(42)
            assert final.output_as(PydanticAnswer).answer == 42
            await chat.run("two", delivery="next_run", poll_interval=0)
            assert requests[0].url.path == "/api/v1/threads"
            assert requests[4].url.path == "/api/v1/threads/thr_1/inbox"
            assert jobs[1]["input"] == {"content": [{"type": "text", "text": "two"}]}
            assert jobs[1]["delivery"] == "next_run"
            assert not hasattr(final, "client")

    asyncio.run(scenario())


@pytest.mark.parametrize("status", ["withdrawn", "failed"])
def test_unconsumed_assigned_run_is_evidence_not_result(status) -> None:
    async def scenario():
        def handle(req):
            if "/inbox/" in req.url.path:
                return httpx.Response(200, json={**entry_view(status=status), "assigned_run_id": "run_1"})
            return httpx.Response(200, json={**run_view(status="completed"), "output": "another entry ran"})

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(InboxEntryError) as captured:
                await client.threads("thr_1").inbox("ent_1").wait()
            assert captured.value.entry.status == status
            assert captured.value.run.id == "run_1"

    asyncio.run(scenario())


@pytest.mark.parametrize("status", ["failed", "waiting", "cancelled", "completed"])
def test_all_run_terminal_states_are_data(status) -> None:
    async def scenario():
        async with Client.public(
            "https://service.example",
            transport=httpx.MockTransport(
                lambda _: httpx.Response(200, json=run_view(status=status)),
            ),
        ) as client:
            assert (await client.runs("run_1").result()).status == status

    asyncio.run(scenario())


@pytest.mark.parametrize("status_code", [200, 201])
def test_blocking_resume_sends_one_mixed_batch_and_returns_successor(status_code) -> None:
    async def scenario():
        def handle(req):
            assert req.url.path == "/api/v1/runs/run_1/resume"
            assert req.headers["idempotency-key"] == "same-key"
            assert json.loads(req.content) == {
                "approvals": {"a1": {"action": "approve"}, "a2": {"action": "deny", "reason": "policy"}},
                "calls": {"c1": {"status": "returned", "value": None}, "c2": {"status": "failed", "message": "bad"}},
                "input": None,
            }
            return httpx.Response(status_code, json=run_view("run_successor"))

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            run = await client.runs("run_1").resume(
                {"a1": Approve(), "a2": Deny(reason="policy"), "c1": Returned(None), "c2": Failed("bad")},
                input=None,
                idempotency_key="same-key",
            )
            assert run.id == "run_successor"

    asyncio.run(scenario())


def test_tool_loop_is_opt_in_and_captures_handler_exceptions() -> None:
    async def scenario():
        request_bodies = []
        waiting = run_view(status="waiting")
        waiting["pending"] = {
            "approvals": [],
            "calls": [{"tool_call_id": "tc1", "tool_name": "review", "arguments": {"x": 5}}],
        }

        def handle(req):
            if req.url.path.endswith("/resume"):
                request_bodies.append(json.loads(req.content))
                return httpx.Response(201, json=run_view("run_2", status="accepted"))
            if req.method == "POST":
                return httpx.Response(201, json=submitted())
            if "/inbox/" in req.url.path:
                return httpx.Response(200, json={**entry_view(status="consumed"), "assigned_run_id": "run_1"})
            if req.url.path.endswith("run_2"):
                return httpx.Response(200, json={**run_view("run_2", status="completed"), "output": "done"})
            return httpx.Response(200, json=waiting)

        def review(x):
            raise ValueError(f"bad {x}")

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            agent = client.agents("agt_1")
            waiting_run = await agent.run("run without tool resolution")
            assert waiting_run.pending_calls[0].tool_name == "review" and not request_bodies
            steps = []
            completed = await agent.run_tools("resolve tools", tools={"review": review}, on_step=steps.append)
            assert completed.text == "done"
            assert [step.status for step in steps] == ["waiting", "completed"]
            assert request_bodies == [{"approvals": {}, "calls": {"tc1": {"status": "failed", "message": "bad 5"}}}]

    asyncio.run(scenario())


@pytest.mark.parametrize("method", ["run", "stream", "wait"])
def test_inbox_blocker_is_authoritative_on_one_read(method):
    async def scenario():
        reads = []

        def handle(request):
            if request.method == "POST":
                assert "input" in json.loads(request.content) and "payload" not in json.loads(request.content)
                return httpx.Response(201, json=submitted())
            if request.url.path.endswith("/stream"):
                return httpx.Response(200, content=b"", headers={"Content-Type": "text/event-stream"})
            reads.append(request.url.path)
            assert request.url.path.endswith("/inbox/ent_1")
            return httpx.Response(200, json={**entry_view(status="pending"), "blocked_by_run_id": "run_blocker"})

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            agent = client.agents("agt")
            with pytest.raises(InboxEntryError, match="blocked by Run run_blocker") as caught:
                if method == "run":
                    await agent.run("next turn")
                elif method == "stream":
                    async with agent.stream("next turn") as stream:
                        await anext(aiter(stream))
                else:
                    await client.threads("thr_1").inbox("ent_1").wait()
        assert len(reads) == 1
        assert caught.value.entry.status == "pending"
        assert caught.value.blocked_by_run_id == caught.value.entry.blocked_by_run_id == "run_blocker"

    asyncio.run(scenario())


def test_steer_incompatible_409_preserves_machine_reason_without_replay():
    async def scenario():
        requests = []

        def handle(request):
            requests.append(request)
            return httpx.Response(
                409,
                json={
                    "error": {
                        "code": "conflict",
                        "message": "Conflict",
                        "request_id": "req",
                        "details": {"kind": "run", "id": "run_active", "reason": "steer_incompatible"},
                    }
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(ConflictError) as caught:
                await client.agents("agt").run("input", thread="thr_1", delivery="steer")
        assert caught.value.reason == "steer_incompatible" and len(requests) == 1

    asyncio.run(scenario())
