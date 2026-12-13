# pyright: strict
"""An external consumer of the installed public SDK types."""

from typing import Literal, assert_type

from a13n import APIStatusError, Client, RawResponse, types


def run_options() -> list[types.RunOptionsInput]:
    return [
        types.RunOptionsInput(environment=types.FreshRunEnvironmentInput(mode="fresh", template_id="envtpl_example")),
        types.RunOptionsInput(
            environment=types.ExistingRunEnvironmentInput(mode="existing", environment_id="env_example")
        ),
        types.RunOptionsInput(environment=types.NoPrimaryEnvironment(mode="none")),
    ]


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


def error_evidence(error: APIStatusError) -> None:
    assert_type(error.headers.get("x-request-id"), str | None)
    assert_type(error.retry_after, str | None)
