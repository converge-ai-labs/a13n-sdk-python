# Errors and recovery

Catch HTTP status errors for actionable Service rejections, and read `run.status` for the result of accepted work.

```python
from a13n import APIStatusError, InboxEntryError, UnknownOutcomeError

try:
    run = await client.agents(agent_id).run("Check the report.")
except APIStatusError as error:
    print(error.status_code, error.reason, error.request_id)
except InboxEntryError as error:
    print(error.entry.id, error.entry.status)
except UnknownOutcomeError as error:
    print("Reconcile submission", error.idempotency_key)
```

## Handle Service rejections separately from execution failures

`A13nError` is the common base. `APIStatusError` has status-specific subclasses. Read `error.status_code`, `error.request_id`, and `error.headers` to diagnose an HTTP rejection even when the body is not a Service error envelope. `error.retry_after` contains the original `Retry-After` header when present. A Service envelope supplies the error code, reason, and details. `UnexpectedResponseError` identifies a malformed or unexpected successful response. Agent business failures are part of the saved Run data. `InboxEntryError` carries the failed or withdrawn entry and its associated `run` when known.

For field-level `400 invalid_argument` errors, iterate `error.field_issues` to read `{field, reason}` pairs in Service order. `error.details` retains the full details object. An invalid Skill policy raises `UnprocessableEntityError` with `error.code == "invalid_skill_policy"`.

## Save the receipt before waiting

Use `entry = await agent.submit(prompt, idempotency_key=key)` and persist `entry.thread_id` and `entry.id`. Recover with `client.threads(thread_id).inbox(entry_id).wait()`; it binds the exact Run once the entry is consumed.

## Recover a queued or interrupted observation

A local timeout or dropped connection may occur while Service continues processing. Reopen observation using the saved receipt or Run ID. A queued entry can have a provisional Run assignment; wait for consumption to establish incorporation.

## Retry a submission with an unknown outcome

Reconcile an `UnknownOutcomeError` before issuing a different operation. Replay an equivalent keyed request with its original key when supported by Service. The SDK makes up to two retries by default on operations listed as safe in the pinned overlay; unsafe writes are not automatically retried. Use `max_retries=0` to disable retry.

## Stop waiting versus stop working

Cancel your local task to stop waiting. Use the native Run cancel command or inbox withdrawal to change remote state, and then query the current resource.

## Verify against your own development Service

Use `client.with_raw_response` for status, response headers and request ID. Enable the `a13n` logger at `DEBUG` or pass `on_request` and `on_response` hooks for redacted HTTP metadata. Keep response bodies out of shared logs when they contain application data.
