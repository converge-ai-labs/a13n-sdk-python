# The resource API

Find a resource directly on `Client`, call it with an ID, then invoke the operation you need.

```python
agent = await client.agents(agent_id).get()
raw = await client.with_raw_response.agents(agent_id).get()
print(raw.status_code, raw.request_id, raw.parsed.id)
```

## Find a resource and inspect its response

Use the same navigation on `client.with_raw_response` to access `status_code`, `headers`, `request_id`, `parsed`, and buffered `content`. Read the [overlay](../contract/sdk-overlay.json) for the operation-to-method map and Service scope if an operation is unfamiliar.

## Traverse more than one page

```python
first_page = await client.agents.list(limit=20)
async for agent in client.agents.list(limit=20):
    print(agent.id)
```

Awaiting returns one page with the Service cursor. Async iteration yields items over all pages, preserving the filters. Pass `cursor=` to start at a saved opaque cursor. The raw view returns one raw page at a time. Bounded catalogs return their entire result when awaited and do not expose a continuation cursor.

## Make a conditional edit

Read the resource, prepare a typed request, and supply `if_match=resource.etag` to an update that requires a precondition. The generated signature reflects whether a request must supply it. Use the version of the resource that owns the precondition. For desktop takeover and handback, get the ETag from `client.environments(environment_id).desktop_control.get()` or its raw response. On `PreconditionFailedError`, read the current version and reconcile the edit.

## Omitted, null, and empty values

An omitted PATCH field leaves the stored value unchanged. Pass `None` to clear a nullable field. Empty collections are explicit values; for example, `AgentUpdate(labels=AgentUpdateLabels.from_dict({}))` sends an empty label map. Secret model fields serialize on the wire and are redacted in the model representation.

```python
from a13n import types

agent = client.agents(agent_id)
current = await agent.get()
renamed = await agent.update(body=types.AgentUpdate(name="Research"), if_match=current.etag)
# The name stays unchanged while the description is cleared.
await agent.update(body=types.AgentUpdate(description=None), if_match=renamed.etag)
```

## Manage periodic budgets

Use `client.budgets` to list policies for a Workspace, Agent, or Service Account. Limit amounts in `BudgetCreate` and `BudgetUpdate` accept a number or a decimal string. Budget responses carry decimal strings; parse them with `Decimal` for comparisons and arithmetic.

```python
from a13n import types

created = await client.budgets.create(
    body=types.BudgetCreate(
        scope=types.BudgetScope.WORKSPACE,
        period=types.BudgetPeriod.MONTH,
        metric=types.BudgetMetric.USD,
        mode=types.BudgetMode.NOTIFY,
        limit_amount="25.50",
    ),
)
budget = client.budgets(created.id)
updated = await budget.update(
    body=types.BudgetUpdate(limit_amount=50, warning_percent=None),
    if_match=created.etag,
)
reset = await budget.reset(if_match=updated.etag)
await budget.delete(if_match=reset.etag)
```

Use `BudgetUpdate(warning_percent=None)` to clear the warning threshold. Monthly budgets default to reset day `1` when created and require a reset day while they remain monthly. Daily budgets require a null reset day. Use `BudgetUpdate(period=types.BudgetPeriod.DAY, reset_day=None)` to switch to a daily budget and clear the reset day in the same request. Omit a field to keep its stored value.

On `client.budgets.list()`, use `scope=types.BudgetScope.WORKSPACE` to filter for Workspace policies; `agent_id` and `principal_id` select target IDs, and `limit` and `cursor` control pagination. Workspace administration is required for budget mutations and Service Account filters.

## Manage external egress credentials

Use `await client.secret_stores.list_types()` to discover store types and profiles, and `client.secret_stores.list()` to find configured stores. For a specific store, use `client.secret_stores(store_id).test()` to probe authentication. Updating or deleting a store requires its current ETag.

To create or rotate an egress credential, supply either an inline `value` or a `secret_ref`. A reference keeps the secret value in the external store.

```python
from a13n import types

credentials = client.environments.egress_credentials
created = await credentials.create(
    body=types.CredentialCreate(
        name="Artifact registry",
        allowed_hosts=["registry.example.com"],
        secret_ref=types.ExternalSecretRef(store_id=store_id, key="registry/token"),
    ),
)
refreshed = await credentials(created.id).refresh()
```

`refresh()` asks Service to re-read the current external reference and returns the credential metadata. Use `credentials(credential_id).value.replace(body=types.CredentialRotation(...), if_match=credential.etag)` to change the source or reference.

## Forward native Model settings

Build bodies from `a13n.types`. Use `ModelConfigInput` for model settings and the image, video, and audio policy types for media characteristics. `HarnessModelCharacteristicsInput(audio_input=types.AudioInputPolicy(max_audio_bytes=10485760))` sets the audio budget explicitly. Service defaults to 10,485,760 Base64-encoded bytes per audio file and in aggregate per model request. Use `RunOptionsInput` for per-turn settings and the Environment, Agent, or Memory management resources for durable settings.

## Browse bounded run history

Use `client.runs(run_id).items.get(limit=...)` to read a recent ordinal window, `before=` for older items, or `after=` for newer items. This is distinct from cursor pagination; follow the returned item ordinals.
