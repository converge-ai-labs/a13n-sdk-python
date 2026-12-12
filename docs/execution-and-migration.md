# Execution settings and migration to 0.19.0

The async Python SDK targets the pinned Service 0.19.0 wire contract. Native operations are available directly from `Client`.

## Set Thread defaults and one Run override

Use native Thread configuration operations for defaults. Pass `options=RunOptionsInput(...)` from `a13n.types` to `agent.run`, `agent.submit`, or `agent.stream` to configure one turn.

Service resolves revision values, Thread defaults, per-turn overrides, and runtime policy for the execution. Read the saved Run configuration for the effective result.

## Update an existing integration

| Workflow                                | Service 0.19.0 SDK                                                                                                                                                                                                               |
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
