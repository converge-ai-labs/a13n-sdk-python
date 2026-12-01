# Execution settings and Service compatibility

SDK 0.9 targets the pinned Service 0.9 wire contract. Calls are async, typed, and made directly from `Client`.

## Set Thread defaults and one Run override

Use native Thread configuration operations for defaults. Pass `options=RunOptionsInput(...)` from `a13n.types` to `agent.run`, `agent.submit`, or `agent.stream` to configure one turn.

## Inheritance belongs to Service

Service resolves revision values, Thread defaults, per-turn overrides, and runtime policy for the execution. Read saved Run configuration for the effective result.

## Request context and the refreshed native surface

Request context is explicit typed body data. When building a request model, omit an optional argument to leave it unspecified, pass `None` to send JSON `null`, and pass an empty collection to send an explicit empty collection.

## Move a 0.8 application to 0.9

| In 0.8                                               | In 0.9                                                                                    |
| ---------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Inbox `entry.result()`                               | `entry.wait()`                                                                            |
| Request or response message field `payload`          | JSON `input`, represented as `input_` on data models                                      |
| Raw Run interrupt route                              | `POST /api/v1/runs/{run_id}/cancel`; `client.runs(run_id).cancel()` keeps its name        |
| Stream delta item reference                          | `ItemPatch`, which contains ordered create and update operations                          |
| Merged request/response models such as `ModelConfig` | Use the directional `ModelConfigInput` and `ModelConfigOutput` types declared by Service. |
| Run snapshot continuation state                      | Start from `snapshot.items` and apply incoming patches to that baseline                   |

A pending inbox entry may report `blocked_by_run_id`. Resolve that Run before waiting again; the SDK raises `InboxEntryError` with the blocking ID. A `ConflictError` with `reason == "steer_incompatible"` means the input could not steer the active Run. Use `delivery="next_run"` if queuing a separate Run matches your intent.
