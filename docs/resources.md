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

## Forward native Model settings

Build bodies from `a13n.types`. For example, use `ModelConfigInput` for model settings and the generated image and video policy types for media characteristics. Use `RunOptionsInput` for per-turn settings and the Environment, Agent, or Memory management resources for durable settings.

## Browse bounded run history

Use `client.runs(run_id).items.get(limit=...)` to read a recent ordinal window, `before=` for older items, or `after=` for newer items. This is distinct from cursor pagination; follow the returned item ordinals.
