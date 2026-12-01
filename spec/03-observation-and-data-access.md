# Observation and data access

## Run preview and saved results

`agent.stream()` and `runs(id).stream()` preview the selected Run's retained Thread traffic. Run preview exposes typed AG-UI events and a root display-text iterator. A stream is one local observation; the caller chooses event or text iteration. The saved Run is the authoritative final response and includes text, structured output, and native status. `Run.output_as` constructs the caller's Pydantic model or dataclass.

## Thread and Session streams

Thread SSE exposes retained cursors and explicit gaps. Cursor checkpoints belong to the application. Session SSE is a snapshot-plus-change connection. The SDK validates envelopes, reassembles fragments and exposes typed item, citation and change data. `reconnect()` opens a new snapshot and marks the reset boundary for the application. The SDK does not implement a separate DisplayFold or synthesize missing application state.

Display deltas carry ordered `ItemPatch` changes. `apply_item_patch(items, patch)` returns changed items from the supplied baseline without mutating it. Apply field changes and content replacements and removals before appending suffixes. A retained `content_refs` preview is not a text prefix; skip appends to its field until a replacement, removal, or new snapshot. A Run snapshot supplies current items without a continuation object.

## Readback and pagination

Cursor operations return one page when awaited and yield items when consumed with `async for`. The SDK preserves filter parameters, traverses empty pages with a continuation and rejects a repeated cursor. Run-item reads use `before` or `after` ordinals and return one window.

## Realtime

The realtime client requests a Service ticket, sends it in the WebSocket subprotocol header, and exchanges JSON control and binary PCM16LE frames. The Run result is read over HTTP even if the observer misses the WebSocket seal. The ticket remains scoped to the issuing origin.

## Lifecycle deliveries

`webhooks.unwrap` verifies Standard Webhooks signature and timestamp over the original bytes and returns a typed lifecycle envelope. The receiver owns durable deduplication by delivery ID and any application side effects.
