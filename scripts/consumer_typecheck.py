# pyright: strict
"""An external consumer of the installed public SDK types."""

from typing import Any, Literal, assert_type

from a13n import APIStatusError, Client, RawResponse, types
from a13n.generated.types import Omit
from a13n.realtime import DesktopOverlayFrame, RealtimeEvent


def run_options() -> list[types.RunOptionsInput]:
    return [
        types.RunOptionsInput(environment=types.FreshRunEnvironmentInput(mode="fresh", template_id="envtpl_example")),
        types.RunOptionsInput(
            environment=types.ExistingRunEnvironmentInput(mode="existing", environment_id="env_example")
        ),
        types.RunOptionsInput(environment=types.NoPrimaryEnvironment(mode="none")),
    ]


async def service_170(client: Client, run: types.Run, credential_id: str, store_id: str) -> None:
    assert_type(run.options, types.RunOptionsOutput)
    assert_type(run.options, types.RunOptions)
    assert_type(run.options.configuration, types.RunConfiguration | Omit | None)
    options = types.RunOptionsInput(
        configuration=types.RunConfigurationInput(private_network_access=types.PrivateNetworkAccess.DENY)
    )
    await client.agents("agt_1").submit("hello", options=options)
    assert_type(await client.secret_stores.list_types(), list[types.SecretStoreType])
    assert_type(await client.secret_stores(store_id).get(), types.SecretStore)
    credentials = client.environments.egress_credentials
    assert_type(await credentials(credential_id).refresh(), types.Credential)
    await credentials.create(body=types.CredentialCreate(["api.example"], "Inline", "value"))
    await credentials.create(
        body=types.CredentialCreate(
            ["api.example"], "External", secret_ref=types.ExternalSecretRef(key="token", store_id=store_id)
        )
    )


async def read(client: Client, run_id: str) -> None:
    result = await client.with_raw_response.runs(run_id).get()
    assert_type(result, RawResponse[types.Run | types.RunCompact | types.TextRead])
    assert_type(result.etag, str | None)
    if isinstance(result.parsed, types.Run):
        run = result.parsed
        assert_type(run.pending_approvals, list[types.PendingCall])
        assert_type(run.pending_calls, list[types.PendingCall])
        if isinstance(run.pending, types.HistoricalDesktopPending):
            assert_type(run.pending.desktop_control_id, str)

    config = types.AgentOverrideInput(tool_search=types.NativeToolSearch(mode="native"))
    if isinstance(config.tool_search, types.NativeToolSearch):
        assert_type(config.tool_search.mode, Literal["native"])


async def service_023(client: Client, budget_id: str) -> None:
    update = types.BudgetUpdate(limit_amount=50, warning_percent=None, enabled=False, reset_hour=0)
    assert_type(update.limit_amount, float | str | Omit)
    assert_type(update.warning_percent, int | Omit | None)
    budget = await client.with_raw_response.budgets(budget_id).get()
    assert_type(budget, RawResponse[types.Budget])
    async for row in client.budgets.list(scope=types.BudgetScope.WORKSPACE):
        assert_type(row, types.Budget)
    catalog = await client.agents.toolsets.list()
    assert_type(catalog, types.ToolsetCatalog)
    assert_type(catalog.discovery_sources[0].default_tool_prefix, str | Literal[False] | Omit | None)
    assert_type(types.McpConfig(url="https://mcp.example/mcp", tool_prefix=False).tool_prefix, str | bool | Omit)
    group = types.ToolSearchGroup(description="Models", platform_groups=[types.PlatformGroup.MODELS])
    assert_type(group.platform_groups, list[types.PlatformGroup] | Omit)
    model = types.HarnessModelCharacteristicsInput(audio_input=types.AudioInputPolicy(max_audio_bytes=10485760))
    assert_type(model.audio_input, types.AudioInputPolicy | Omit)


def media_profiles_and_usage_limits() -> None:
    request = types.MediaProfileOverrideInput(supported_audio_media_types=None)
    response = types.MediaProfileOverrideOutput(supported_audio_media_types=None)
    assert_type(request.supported_audio_media_types, list[str] | Omit | None)
    assert_type(response.supported_audio_media_types, list[str] | Omit | None)
    assert_type(types.UsageLimitsInput().additional_properties, dict[str, Any])
    assert_type(types.UsageLimitsOutput().additional_properties, dict[str, Any])


def desktop_overlay(frame: RealtimeEvent) -> None:
    if isinstance(frame, DesktopOverlayFrame):
        assert_type(frame.type, Literal["desktop_overlay"])
        assert_type(frame.snapshot.target, types.OverlayTarget | None)
        assert_type(frame.snapshot.virtual_cursor, types.OverlayCursor | None)
        assert_type(
            frame.snapshot.items,
            list[types.OverlayArrow | types.OverlayLabel | types.OverlayPoint | types.OverlayShape],
        )


def error_evidence(error: APIStatusError) -> None:
    assert_type(error.headers.get("x-request-id"), str | None)
    assert_type(error.retry_after, str | None)
