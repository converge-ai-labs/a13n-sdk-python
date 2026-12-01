# Execution settings and Service compatibility

SDK 0.8 targets the pinned Service 0.8 wire contract. Calls are async, typed, and made directly from `Client`.

## Set Thread defaults and one Run override

Use native Thread configuration operations for defaults. Pass `options=RunOptions(...)` from `a13n.types` to `agent.run`, `agent.submit`, or `agent.stream` to configure one turn.

## Inheritance belongs to Service

Service resolves revision values, Thread defaults, per-turn overrides, and runtime policy for the execution. Read saved Run configuration for the effective result.

## Request context and the refreshed native surface

Request context is explicit typed body data. When building a request model, omit an optional argument to leave it unspecified, pass `None` to send JSON `null`, and pass an empty collection to send an explicit empty collection.

## Move a 0.7 application to 0.8

| Before                                           | In 0.8                                                                              |
| ------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `client.api.agents(...)`                         | `client.agents(...)`                                                                |
| `response.value`                                 | The typed return value; use `client.with_raw_response` for response evidence        |
| Agent start/send and `Interaction`               | `agent.submit`, `agent.run`, `agent.stream`, or local `agent.chat`                  |
| `RunOutcome`                                     | Saved `Run` with `status`, `text`, `output_as(...)`, and pending interaction fields |
| `Client(url)` for anonymous work                 | `Client.public(url)`                                                                |
| Workspace arguments on individual calls          | Login-session `client.with_options(workspace=...)`                                  |
| Public `UNSET`                                   | Leave the keyword or model field unspecified                                        |
| `list()` plus separate `pages()` or `iter_all()` | `await collection.list()` or `async for item in collection.list()`                  |

Import data models from `a13n.types`. For unified request/response models, import the common name such as `ModelConfig`.
