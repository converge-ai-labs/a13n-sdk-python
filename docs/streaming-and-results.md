# Streaming and results

Use the live stream to update your UI; use the saved Run when recording the outcome.

```python
async with client.agents(agent_id).stream("Write a short summary.") as stream:
    async for chunk in stream.text_stream:
        print(chunk, end="", flush=True)
    run = await stream.result()
```

## Read a finished response

`run.status` describes the result and `run.text` provides the saved visible text, when present. `run.output_as(MyModel)` decodes saved structured output into a Pydantic model or dataclass. Fetch an existing Run with `client.runs(run_id).get()` or wait for its settled state with `client.runs(run_id).result()`.

## Add a live text preview

Iterate the stream itself to receive typed AG-UI events, including citation events, or iterate `stream.text_stream` for text. These are two views of one local observation; choose one per stream. Read `stream.result()` for final text, structured output, and status. A gap or an interrupted observation can omit live text.

## Own the observation lifetime

Use `async with` or `await stream.aclose()` to close local observation. To stop remote work, use `await client.runs(run_id).cancel()`. Check the saved Run afterward to observe its disposition.

## Bound how long you wait

Pass `timeout=` and `poll_interval=` to `agent.run`, `agent.stream`, or `entry.wait` to tune local waiting. A local deadline does not set the Service execution deadline.

## When you need Thread-wide events

`client.threads(thread_id).stream()` observes the retained Thread feed. A caller can supply the Service cursor to resume from durable application progress. Persist a checkpoint after applying a frame, and rebuild your view when Service signals a gap.

## Observe a Session snapshot connection

```python
async with client.sessions(session_id).stream() as stream:
    async for frame in stream:
        print(frame.event_type)
```

Session streams expose typed Thread state, Run items, deltas, gaps, Schedule events, Occurrence events, app readiness, and pending interaction frames. Fragmented items and citations are assembled before delivery to the caller. `stream.reconnect()` opens a fresh snapshot connection, so replace any local projection on its new snapshot boundary. The SDK preserves new occurrence status strings in `frame.data.occurrence.status.value`; include a fallback when branching on known statuses.

## Read a saved display value

Use `client.runs(run_id).items.get(before=..., limit=...)` or `after=...` to page by display ordinal. Use the associated item or content resource for separately retained content. See [the resource API](resources.md) for raw responses and cursor paging.

## Apply display patches to a saved baseline

`Delta.item` and `ThreadFrame.item` carry typed `ItemPatch` data when a delta changes the display. Start from saved items or a Session snapshot and apply each patch in order:

```python
from a13n import apply_item_patch

items = {item.id: item for item in snapshot.items}
for item in apply_item_patch(items, delta.item):
    items[item.id] = item
```

The helper returns the changed items without mutating your baseline. A `waiting` item represents an open tool call awaiting a response. On a gap or reset, read a fresh baseline before applying further patches.
