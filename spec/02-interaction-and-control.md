# Interaction and control

## Inputs and submission

`Agent.submit`, `Agent.run` and `Agent.stream` accept text or typed content parts, including Assets. A fresh submission creates a Thread; an existing Thread receives an inbox entry; a fork uses the source Run's native fork operation. The caller can set the delivery policy, per-run options and idempotency key. `Agent.chat` binds a Thread locally for sequential turns.

## Incorporation and exact outcomes

The inbox handle establishes its Run identity only from the `consumed` entry's assigned Run. A provisional assignment is not an incorporation boundary. `entry.wait()` and the higher-level Run helpers use the entry response’s `blocked_by_run_id` directly and report it in `InboxEntryError` without reading a separate Thread or Run to infer the blocker. A failed or withdrawn entry raises `InboxEntryError`, carrying the observed entry and the associated Run if available. Saved wait and terminal states settle `Run.result`; waiting is an application action point, not automatic approval.

## Control and successors

| Surface                             | Command and result boundary                                                                                                                              |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Blocking approvals and client calls | `runs(id).resume(answers)` submits one batch and binds the distinct successor Run.                                                                       |
| Asynchronous tool executions        | `threads(id).tool_executions(execution_id).respond(...)` resolves an external execution on the Thread. `succeed` and `fail` build typed response bodies. |
| MCP input                           | `runs(id).mcp_inputs(request_id)` responds using the native accept, decline or cancel action.                                                            |
| Stop                                | `runs(id).cancel()` requests Service interruption. Verify completion with the saved Run.                                                                 |

The tool runner is explicit opt-in. It dispatches local tools by name with native arguments, reports tool exceptions as a failed answer, and bounds the number of resume rounds. Approval and step callbacks are local application hooks.
