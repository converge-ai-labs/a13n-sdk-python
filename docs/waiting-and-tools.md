# Waiting, approvals, questions, and client tools

Service has three independent interaction surfaces. Each continuation uses the identifier and operation for that surface.

| Surface                               | SDK call                                                                 | Result               |
| ------------------------------------- | ------------------------------------------------------------------------ | -------------------- |
| Blocking approvals and client calls   | `client.runs(run_id).resume(answers)`                                    | Successor Run handle |
| Asynchronous external tool executions | `client.threads(thread_id).tool_executions(execution_id).succeed(value)` | Updated execution    |
| MCP input requests                    | `client.runs(run_id).mcp_inputs(request_id).accept(content)`             | Response accepted    |

## Inspect the complete pending batch

A waiting Run's `pending` carries blocking approvals and tool calls. Read it from the saved Run response and send all required answers together. Use `Approve()`, `Deny()`, `Returned(value)`, or `Failed(message)` from `a13n`.

```python
from a13n import Approve, Returned

successor = await client.runs(run_id).resume(
    {
        approval_id: Approve(),
        call_id: Returned({"accepted": True}),
    }
)
run = await successor.result()
```

## Declare a client tool

The Service Agent requires a registered client tool before it can request that tool from your application. Register its definition in Agent configuration and pass the corresponding callable to the explicit tool runner.

```python
run = await agent.run_tools(
    "Check ticket 42.",
    tools={"lookup_ticket": lambda ticket_id: lookup(ticket_id)},
    max_rounds=10,
)
```

`run_tools` dispatches registered callables with the request arguments, awaits async callables, and sends `Failed(str(exc))` for tool exceptions. Add `on_approval` to decide approval requests and `on_step` to observe Runs during the loop. Plain `run` and `stream` perform no local tool execution.

## Return an application-owned tool result

Use `client.threads(thread_id).tool_executions.list()` to locate an async external execution. Use `succeed(value)` or `fail(message)` on its handle, or `respond(body=...)` for direct wire control. The execution result remains separate from the incorporating Run result.

## Answer a question and optionally add a message

Return blocking tool or question data with `Returned(value)`. Pass `input=` to `resume()` to send additional input when the Service accepts it. MCP inputs have their own `accept(content)`, `decline()`, and `cancel()` methods.

## Control an Environment desktop

Use the native desktop resources under `client.environments(environment_id).desktop_viewer(body=...)`. Desktop leases and viewer endpoints have their own lifecycle; follow the Service response for state and deadlines.

## Branch instead of resuming

Use `agent.run(prompt, fork=run_id)` to branch from a saved Run and submit new input. Use `resume()` to answer a current blocking request on its existing execution lineage.
