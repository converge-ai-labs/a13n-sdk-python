"""Run the installed Python SDK against the disposable Service 0.8+ fixture.

The runner owns provisioning and teardown. This program reports pass/fail and
fixture IDs; it never prints request bodies or credentials.
"""

from __future__ import annotations

import asyncio
import json
import os
from dataclasses import dataclass
from pathlib import Path

from a13n import Client, InboxEntryError, apply_item_patch, types

HELLO = "Hello from a13n scripted model."


@dataclass
class Structured:
    ok: bool
    answer: int


def required(name: str) -> str:
    if not (value := os.getenv(name)):
        raise RuntimeError(f"{name} is required")
    return value


def preview_status(preview: str) -> str:
    assert not preview or HELLO.startswith(preview), "Live preview is not a prefix of the saved text"
    if not preview:
        return "not_observed"
    return "complete" if preview == HELLO else "partial"


async def verify() -> dict[str, str]:
    url = required("A13N_SERVICE_URL")
    key = required("A13N_API_KEY")
    agent_id = required("A13N_AGENT")
    client_tool_agent = required("A13N_CLIENT_TOOL_AGENT")
    async_tool_agent = required("A13N_ASYNC_TOOL_AGENT")
    ca_bundle = os.getenv("A13N_CA_BUNDLE")
    async with Client.public(url, ca_bundle=ca_bundle) as public:
        assert (await public.with_raw_response.health()).status_code == 200
        assert (await public.with_raw_response.ready()).status_code == 200
    async with Client(url, key, ca_bundle=ca_bundle) as client:
        assert agent_id in [agent.id async for agent in client.agents.list()]
        agent = client.agents(agent_id)
        first = await agent.run("say hello")
        assert first.status == "completed" and first.text == HELLO
        raw = await client.with_raw_response.runs(first.id).get()
        assert raw.status_code == 200 and isinstance(raw.parsed, types.Run) and raw.parsed.id == first.id
        assert raw.headers.get("etag", raw.parsed.etag) == raw.parsed.etag

        chat = agent.chat(thread=first.thread_id)
        structured = await chat.run("[json]")
        assert structured.thread_id == first.thread_id
        assert structured.output_as(Structured) == Structured(ok=True, answer=42)
        async with agent.stream("say hello") as stream:
            chunks = [text async for text in stream.text_stream]
            streamed = await stream.result()
        assert streamed.text == HELLO
        stream_preview = preview_status("".join(chunks))
        items = await client.runs(streamed.id).items.get(limit=2)
        assert items.items
        # Use the exact saved projection as a baseline for a typed patch.
        item = items.items[0]
        assert isinstance(item, types.Item)
        patch = types.ItemPatch.from_dict(
            {"changes": [{"op": "update", "id": item.id, "fields": {"state": "waiting"}}]}
        )
        [changed] = apply_item_patch({item.id: item}, patch)
        assert changed.state is types.ItemState.WAITING and changed.id == item.id and item.state != changed.state

        submitted = await agent.submit("say hello")
        recovered = client.threads(submitted.thread_id).inbox(submitted.id)
        recovered_entry = await recovered.get(view=types.ReadView.DETAILED)
        assert isinstance(recovered_entry, types.InboxEntry)
        assert recovered_entry.input_.to_dict()["content"] == [{"type": "text", "text": "say hello"}]
        assert (await recovered.wait()).text == HELLO
        failed = await agent.run("[fail]")
        assert failed.status == "failed"

        holding = await agent.submit("[hold]")
        async with asyncio.timeout(60):
            while True:
                entry = await holding.get()
                if isinstance(entry, types.InboxEntry) and entry.status == "consumed" and entry.assigned_run_id:
                    break
                await asyncio.sleep(0.1)
        held = client.runs(entry.assigned_run_id)
        await held.cancel()
        assert (await held.result()).status == "cancelled"

        blocker_agent = client.agents(client_tool_agent)
        blocker = await blocker_agent.run("[tool]")
        assert blocker.status == "waiting"
        waiting_items = await client.runs(blocker.id).items.get()
        assert any(item.state == types.ItemState.WAITING for item in waiting_items.items)
        queued = await blocker_agent.submit("say hello", thread=blocker.thread_id, delivery="next_run")
        try:
            await queued.wait(timeout=15)
        except InboxEntryError as error:
            assert error.entry.id == queued.id and error.blocked_by_run_id == blocker.id
        else:
            raise AssertionError("Entry waiting on a blocking client tool should report the blocking Run")

        reviewed = await blocker_agent.run_tools(
            "[tool]",
            tools={"local_review": lambda **_: "accepted by Python SDK"},
        )
        assert reviewed.status == "completed" and reviewed.text is not None
        assert reviewed.text.startswith("Reviewed:") and "accepted by Python SDK" in reviewed.text

        pending = await client.agents(async_tool_agent).submit("[async_tool]")
        executions = client.threads(pending.thread_id).tool_executions
        async with asyncio.timeout(60):
            while True:
                result = await executions.list(active=True, kind="external")
                target = next((item for item in result.items if item.tool_name == "async_review"), None)
                if target is not None:
                    break
                await asyncio.sleep(0.1)
        execution = executions(target.execution_id)
        succeeded = await execution.succeed("accepted asynchronously")
        assert succeeded.execution_id == target.execution_id and succeeded.status == "succeeded"
        assert (await pending.wait()).status == "completed"

        asset = await client.assets.upload(b"SDK asset upload\n", filename="acceptance.txt")
        assert (await client.assets(asset.id).get()).id == asset.id
        assert (await client.with_raw_response.assets(asset.id).content.get()).content == b"SDK asset upload\n"

    if creds_file := os.getenv("A13N_LOGIN_CREDENTIALS_FILE"):
        creds = json.loads(Path(creds_file).read_text())
        async with await Client.login_session(
            url,
            email=creds["email"],
            password=creds["password"],
            ca_bundle=ca_bundle,
        ) as login:
            assert (await login.users.me.get()).id
            scoped = login.with_options(workspace=creds["workspace_id"])
            assert agent_id in [agent.id async for agent in scoped.agents.list()]
    return {
        "sdk": "python",
        "service_acceptance": "passed",
        "run_id": first.id,
        "stream_preview": stream_preview,
        "async_execution_id": target.execution_id,
    }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(verify())))
