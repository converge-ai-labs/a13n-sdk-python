# Execution settings and migration to 1.0.0

`a13n` 1.0.0 targets the Service 1.0.0 wire contract. Native operations are available directly from `Client`.

## Set Thread defaults and one Run override

Use native Thread configuration operations for defaults. Pass `options=RunOptionsInput(...)` from `a13n.types` to `agent.run`, `agent.submit`, or `agent.stream` to configure one turn.

Service resolves revision values, Thread defaults, per-turn overrides, and runtime policy for the execution. Read the saved Run configuration for the effective result.

With Service 1.7.0, set `RunConfigurationInput(private_network_access=types.PrivateNetworkAccess.DENY)` inside `RunOptionsInput(configuration=...)` to request that the Run reject private-network access. Use `None` to inherit the policy. `RunOptions` and `RunConfiguration` are response aliases for `RunOptionsOutput` and `RunConfigurationOutput`; existing imports continue to work.

## Keep raw MCP and connector tool names when upgrading

Service enables Connection tool prefixes by default. For newly saved `McpConfig` and `ConnectorConfig` configurations, omitting `tool_prefix` or setting it to `True` derives a prefix from the Connection name. Use `tool_prefix=False` to keep existing raw names, or pass a string for a stable custom prefix. Existing revisions that stored no prefix continue to use raw names; new revisions and Run overrides can inherit the Connection default.

```python
from a13n import types

config = types.McpConfig(url="https://mcp.example/mcp", tool_prefix=False)
selection = types.ConnectionSelection(connection_id=connection_id, tool_prefix=False)
```

Use a string on `ConnectionSelection` to override a Connection's default for that selection. On readback, `tool_prefix_explicit` distinguishes a stored explicit prefix from an inherited prefix when Service records that distinction. To inspect discovery names, call `client.agents.toolsets.list(connection_ids=[connection_id])` and read each `discovery_sources` entry's `default_tool_prefix` and `fallback_group_name`.

## Select platform tool groups

Set `ToolSearchGroup.platform_groups` to specific `PlatformGroup` values, such as `PlatformGroup.AGENTS` and `PlatformGroup.MODELS`. Omit `platform=True` when selecting specific groups; that flag claims all platform toolsets for the group.

## Update an existing integration

| Workflow                                | Service 1.0.0 SDK                                                                                                                                                                                                                |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Archive a Schedule                      | `client.schedules(schedule_id).archive(if_match=schedule.etag)` returns the archived `Schedule`.                                                                                                                                 |
| Retire an Asset                         | `client.assets(asset_id).retire(if_match=asset.etag)` returns the retired `Asset`.                                                                                                                                               |
| Select an Environment mount             | Bind its `mount_name` with `client.threads(thread_id).environments(mount_name)`.                                                                                                                                                 |
| Read or change desired Browser bindings | Use `client.threads(thread_id).browsers.get()` or `.replace(body=..., if_match=...)`. The read returns bindings in default-first order; its raw response carries the Thread's ETag.                                              |
| Change a Connector Trigger's lifecycle  | Call `.enable()`, `.pause()`, `.reconcile()` or `.retire()` on `client.connectors.triggers(trigger_id)` with the current ETag.                                                                                                   |
| Read Run history or totals              | `client.runs.list(...)` returns `RunPage` with `RunListItem` entries. `client.runs(run_id).get(view=types.ReadView.COMPACT)` returns `RunCompact`. `client.runs.summarize(sealed_after=...)` returns the aggregate `RunSummary`. |
| List archived Connections               | Supply `archive_view=types.ListConnectionsArchiveView.ARCHIVED` to `client.connections.list()`.                                                                                                                                  |
| Read effective Model pricing            | Call `client.models(key).pricing()`. Pricing entries expose `context_window_tokens`.                                                                                                                                             |

For PATCH requests, omit a field to preserve it. Set a nullable field to `None` to clear it. For example, `AgentUpdate(description=None)` clears the description while preserving the Agent's name and labels. The cleared description reads back as an empty string. Passing an empty collection sends the collection as an explicit value. See [conditional edits](resources.md#make-a-conditional-edit) for how to obtain the right ETag.
