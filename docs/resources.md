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

Awaiting returns one page with the Service cursor. Async iteration yields items over all pages, preserving the filters. Pass `cursor=` to start at a saved opaque cursor. The raw view returns one raw page at a time.

## Make a conditional edit

Read the resource, prepare a typed request, and supply `if_match=resource.etag` to an update that requires a precondition. The generated signature reflects whether a request must supply it. Decode `PreconditionFailedError` as a conflict to reconcile with the current version.

## Omitted, null, and empty values

Leave an optional keyword unset to omit it from the request. Explicit `None` sends `null` where Service supports it. Empty strings, lists, and mappings are sent as provided. Secret model fields serialize on the wire and are redacted in the model representation.

## Forward native Model settings

Build bodies from `a13n.types`. For example, use `ModelConfigInput` for model settings and the generated image and video policy types for media characteristics. Use `RunOptionsInput` for per-turn settings and the Environment, Agent, or Memory management resources for durable settings.

## Browse bounded run history

Use `client.runs(run_id).items.get(limit=...)` to read a recent ordinal window, `before=` for older items, or `after=` for newer items. This is distinct from cursor pagination; follow the returned item ordinals.
