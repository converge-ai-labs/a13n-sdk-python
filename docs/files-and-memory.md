# Files and Memory

Upload an Asset to attach a local file. Use Memory files for shared, revisable text that later work can read or modify.

## Attach a local document

```python
asset = await client.assets.upload("notes.pdf")
run = await client.agents(agent_id).run(["Summarize these notes.", asset])
```

Use `assets.upload(data, filename="notes.txt")` for bytes. The helper chooses a MIME type using its built-in map; pass `content_type=` to override it. Pass the same `idempotency_key=` when retrying an equivalent upload after an uncertain response.

## Download a stored asset

Use `await client.with_raw_response.assets(asset_id).content.get()` to read the stored bytes and response headers.

## Create reusable project notes

`client.memories.create(body=...)` creates a Memory. File operations live under `client.memories(memory_id).files`; select a file with its logical path, such as `files("notes/planning.md")`.

## Mount notes in a conversation

Use a Memory mount in the Agent or execution configuration when the runtime should read shared notes. Its configured path and permissions apply to the execution.

## Share notes through a Memory Space

Use `client.memories.spaces` to manage Memory Spaces. The Service selects eligible spaces using the configured Rules and Session scope.

## Update a note without losing another writer's changes

```python
file = client.memories(memory_id).files("notes/planning.md")
current = await file.read()
updated = await file.replace(body=replacement, if_match=current.etag)
```

When Service rejects a stale tag, reread the file, reconcile changes, and retry with the new tag. Pass `if_match=` on operations that require it; `current.etag` uses the file's storage ID and version.

## Understand revisions before restoring

Use `client.memories(memory_id).revisions` to browse retained revisions. Consult the generated method signature for required preconditions before restoring an older version.

## Read provenance

Service may include Memory provenance on saved Runs and items. Inspect the saved response for source IDs, paths, and truncation information.
