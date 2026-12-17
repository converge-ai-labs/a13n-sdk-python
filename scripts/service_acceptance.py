"""Run the installed Python SDK against the disposable Service 0.23.0 fixture.

The runner owns provisioning and teardown. This program reports pass/fail and
fixture IDs; it never prints request bodies or credentials.
"""

from __future__ import annotations

import asyncio
import json
import os
from dataclasses import dataclass
from datetime import timedelta
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from a13n import (
    BadRequestError,
    Client,
    InboxEntryError,
    InternalServerError,
    NotFoundError,
    PreconditionFailedError,
    apply_item_patch,
    types,
)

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


async def verify_management_contract(client: Client, first: types.Run, asset: types.Asset) -> None:
    agent = client.agents(first.agent_id)
    current = await agent.get()
    description = "Installed SDK PATCH acceptance"
    described = await agent.update(body=types.AgentUpdate(description=description), if_match=current.etag)
    updated = await agent.update(body=types.AgentUpdate(name=f"{current.name} (acceptance)"), if_match=described.etag)
    assert updated.description == description
    cleared = await agent.update(body=types.AgentUpdate(description=None), if_match=updated.etag)
    assert cleared.description == "" and (await agent.get()).description == ""
    try:
        await agent.update(body=types.AgentUpdate(name=""), if_match=cleared.etag)
    except BadRequestError as error:
        assert error.status_code == 400 and error.code == types.ErrorCode.INVALID_ARGUMENT
        assert error.details["fields"] == error.field_issues
        assert {"field": "body.name", "reason": "string_too_short"} in error.field_issues
    else:
        raise AssertionError("An empty Agent name should produce a field-level invalid_argument")

    scheduled = await client.schedules.create(
        body=types.ScheduleCreate(
            name="SDK archive acceptance",
            invocation=types.ScheduleInvocationInput(
                agent_id=first.agent_id,
                agent_revision_id=None,
                payload=types.MessagePayload(content=[types.TextPart(text="say hello")]),
            ),
            schedule=types.OnceSchedule(type_="once", run_at=first.created_at + timedelta(days=1)),
            state=types.ScheduleCreateState.PAUSED,
        ),
        idempotency_key=str(uuid4()),
    )
    archived = await client.schedules(scheduled.id).archive(if_match=scheduled.etag)
    assert archived.id == scheduled.id and archived.state == types.ScheduleState.ARCHIVED
    assert archived.archived_at is not None
    retired = await client.assets(asset.id).retire(if_match=asset.etag)
    assert retired.id == asset.id and retired.retired_at is not None

    sealed_after = first.created_at - timedelta(minutes=1)
    summary = await client.runs.summarize(
        sealed_after=sealed_after, agent_id=first.agent_id, session_ids=[first.session_id]
    )
    assert isinstance(summary, types.RunSummary) and isinstance(summary.completed, int) and summary.completed >= 1
    assert first.agent_revision_id is not None
    runs = await client.runs.list(
        sealed_after=sealed_after, agent_id=first.agent_id, agent_revision_id=first.agent_revision_id
    )
    assert any(isinstance(run, types.RunListItem) and run.id == first.id for run in runs.items)
    compact = await client.runs(first.id).get(view=types.ReadView.COMPACT)
    assert isinstance(compact, types.RunCompact) and compact.id == first.id

    bindings = await client.with_raw_response.threads(first.thread_id).browsers.get()
    assert bindings.status_code == 200 and bindings.parsed.items == []
    etag = bindings.etag
    assert etag is not None and etag == bindings.headers["etag"]
    assert etag.startswith(f'"{first.thread_id}:')
    # The fixture allows this origin; the connection is only stored, never contacted.
    connection = await client.connections.create(
        body=types.ConnectionCreate(
            type_="mcp",
            name="SDK archive acceptance",
            config=types.McpConfig(url="http://model:8080/mcp", tool_prefix=False),
        )
    )
    assert not connection.archived
    await verify_toolset_discovery(client, connection.id)
    archived_connection = await client.connections(connection.id).update(
        body=types.ConnectionUpdate(archived=True), if_match=connection.etag
    )
    assert archived_connection.archived
    archived_connections = await client.connections.list(archive_view=types.ListConnectionsArchiveView.ARCHIVED)
    assert connection.id in {item.id for item in archived_connections.items if item.archived}
    assert connection.id not in {item.id async for item in client.connections.list()}

    revision = await agent.revisions(first.agent_revision_id).get()
    assert isinstance(revision, types.AgentRevision)
    pricing = await client.models(revision.config.model).pricing()
    assert isinstance(pricing.status, types.PricingStatus)
    assert pricing.effective_pricing is None and pricing.source is None  # Scripted model has no catalog price.


async def verify_budgets(client: Client) -> None:
    raw = client.with_raw_response.budgets
    created = await raw.create(
        body=types.BudgetCreate(
            scope=types.BudgetScope.WORKSPACE,
            metric=types.BudgetMetric.USD,
            period=types.BudgetPeriod.DAY,
            mode=types.BudgetMode.NOTIFY,
            limit_amount="25.50",
            warning_percent=80,
        )
    )
    budget = raw(created.parsed.id)
    deleted = False
    try:
        assert created.status_code == 201 and created.etag == created.parsed.etag
        assert Decimal(created.parsed.limit_amount) == Decimal("25.50") and created.parsed.warning_percent == 80
        assert created.parsed.id in {item.id async for item in client.budgets.list(scope=types.BudgetScope.WORKSPACE)}
        fetched = await budget.get()
        assert fetched.status_code == 200 and fetched.etag == created.etag

        updated = await budget.update(
            body=types.BudgetUpdate(limit_amount=50, warning_percent=None), if_match=fetched.parsed.etag
        )
        assert updated.status_code == 200 and updated.etag == updated.parsed.etag != fetched.etag
        assert Decimal(updated.parsed.limit_amount) == 50 and updated.parsed.warning_percent is None
        assert updated.parsed.period == created.parsed.period and updated.parsed.mode == created.parsed.mode
        reset = await budget.reset(if_match=updated.parsed.etag)
        assert reset.status_code == 200 and reset.etag == reset.parsed.etag != updated.etag
        assert reset.parsed.last_reset_at is not None
        try:
            await budget.delete(if_match=updated.parsed.etag)
        except PreconditionFailedError as error:
            assert error.status_code == 412 and error.code == types.ErrorCode.PRECONDITION_FAILED
        else:
            deleted = True
            raise AssertionError("A stale budget ETag should produce precondition_failed")
        removed = await budget.delete(if_match=reset.parsed.etag)
        deleted = True
        assert removed.status_code == 204 and removed.parsed is None
        try:
            await budget.get()
        except NotFoundError as error:
            assert error.status_code == 404 and error.code == types.ErrorCode.NOT_FOUND
        else:
            raise AssertionError("Deleted budget should return not_found")
    finally:
        if not deleted:
            try:
                latest = await budget.get()
            except NotFoundError:
                pass
            else:
                await budget.delete(if_match=latest.parsed.etag)


async def verify_toolset_discovery(client: Client, connection_id: str) -> None:
    catalog = await client.agents.toolsets.list(connection_ids=[connection_id])
    [source] = [item for item in catalog.discovery_sources if item.id == connection_id]
    assert source.kind == types.DiscoverySourceKind.CONNECTIONS
    assert source.default_tool_prefix is False
    assert isinstance(source.fallback_group_name, str) and source.fallback_group_name.startswith("conn-")
    assert source.group_name == source.fallback_group_name


async def verify_catalogs(client: Client) -> None:
    providers = await client.with_raw_response.providers.types(types.ListProviderTypesKind.MODEL).list()
    assert providers.status_code == 200 and providers.parsed.items
    catalog = await client.with_raw_response.models.catalog.list()
    assert catalog.status_code == 200 and isinstance(catalog.parsed, types.ModelCatalog)


async def verify_login_contract(url: str, ca_bundle: str | None, creds_file: str, agent_id: str) -> None:
    creds = json.loads(Path(creds_file).read_text())
    async with await Client.login_session(
        url, email=creds["email"], password=creds["password"], ca_bundle=ca_bundle
    ) as login:
        assert (await login.users.me.get()).id
        for read in (login.providers.types(types.ListProviderTypesKind.MODEL).list, login.models.catalog.list):
            try:
                await read()
            except BadRequestError as error:
                assert error.status_code == 400
            else:
                raise AssertionError("Catalog read requires X-Workspace-ID for login sessions")
        scoped = login.with_workspace(creds["workspace_id"])
        await verify_catalogs(scoped)
        assert agent_id in [agent.id async for agent in scoped.agents.list()]
        workspace = await scoped.workspaces(creds["workspace_id"]).get()
        apps = await scoped.organizations(workspace.organization_id).app_plugins.list()
        for app in apps.items:
            assert isinstance(app, types.AppView)
            assert isinstance(app.provider_types, list)
            assert all(isinstance(provider, types.ProviderTypeRef) for provider in app.provider_types)


async def verify_run_environments(client: Client, agent_id: str) -> None:
    agent = client.agents(agent_id)
    run = await agent.run(
        "say hello", options=types.RunOptionsInput(environment=types.NoPrimaryEnvironment(mode="none"))
    )
    assert run.status == "completed" and run.text == HELLO
    assert isinstance(run.options.environment, types.NoPrimaryEnvironment)
    assert not run.environment_mounts

    # The disposable stack has no Environment provider account. Check both
    # selectors via the retained dispatch refusal and its stored options.
    for selected, output_type in (
        (
            types.FreshRunEnvironmentInput(mode="fresh", template_id=f"envtpl_{uuid4().hex}"),
            types.FreshRunEnvironmentOutput,
        ),
        (
            types.ExistingRunEnvironmentInput(mode="existing", environment_id=f"env_{uuid4().hex}"),
            types.ExistingRunEnvironmentOutput,
        ),
    ):
        entry = await agent.submit("say hello", options=types.RunOptionsInput(environment=selected))
        try:
            await entry.wait(timeout=15)
        except InboxEntryError as error:
            assert error.entry.status == "failed" and error.entry.assigned_run_id is None
            observed = error.entry.options.environment
            assert isinstance(observed, output_type)
            assert all(observed.to_dict()[key] == value for key, value in selected.to_dict().items())
        else:
            raise AssertionError(f"Run selection should reject the missing {selected.mode} Environment")


async def verify() -> dict[str, str]:
    url = required("A13N_SERVICE_URL")
    key = required("A13N_API_KEY")
    agent_id = required("A13N_AGENT")
    client_tool_agent = required("A13N_CLIENT_TOOL_AGENT")
    async_tool_agent = required("A13N_ASYNC_TOOL_AGENT")
    creds_file = required("A13N_LOGIN_CREDENTIALS_FILE")
    ca_bundle = os.getenv("A13N_CA_BUNDLE")
    async with Client.public(url, ca_bundle=ca_bundle) as public:
        assert (await public.with_raw_response.health()).status_code == 200
        assert (await public.with_raw_response.ready()).status_code == 200
    async with Client(url, key, ca_bundle=ca_bundle) as client:
        await verify_catalogs(client)
        await verify_budgets(client)
        await verify_run_environments(client, agent_id)
        assert agent_id in [agent.id async for agent in client.agents.list()]
        agent = client.agents(agent_id)
        first = await agent.run("say hello")
        assert first.status == "completed" and first.text == HELLO
        raw = await client.with_raw_response.runs(first.id).get()
        assert raw.status_code == 200 and isinstance(raw.parsed, types.Run) and raw.parsed.id == first.id
        assert raw.etag == raw.parsed.etag
        # The source fixture leaves Traces unconfigured. Exercise SDK query
        # admission and the declared dependency error on the real route.
        try:
            await client.traces.list(run_id=first.id, skill_available="sdk-acceptance-not-installed")
        except InternalServerError as error:
            assert error.status_code == 503 and error.code == "unavailable"
            assert error.details.get("dependency") == "trace"
        else:
            raise AssertionError("The fixture has no Trace query backend")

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
        await verify_management_contract(client, first, asset)

    await verify_login_contract(url, ca_bundle, creds_file, agent_id)
    return {
        "sdk": "python",
        "service_acceptance": "passed",
        "run_id": first.id,
        "stream_preview": stream_preview,
        "async_execution_id": target.execution_id,
    }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(verify())))
