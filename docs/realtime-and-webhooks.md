# Realtime and webhooks

Use a realtime connection when your application exchanges audio or control messages with a live Run. Use webhooks to receive signed lifecycle facts independently of a live client connection.

## Open a realtime session

```python
from a13n.types import RealtimeSessionCreate

availability = await client.realtime.availability()
ticket = await client.realtime.create_session(body=RealtimeSessionCreate(agent_id=agent_id))
async with client.realtime.connect(ticket) as realtime:
    await realtime.input("Say hello.")
    async for frame in realtime:
        handle_frame(frame)
    run = await realtime.result()
```

Send binary PCM16LE with `send_audio()`; use `commit_audio()`, `interrupt(played_bytes)`, or `stop()` for control. `audio_input_hz` and `audio_output_hz` are negotiated by Service. Receive binary audio as `PCMFrame` and JSON as typed control frames. `result()` reads the saved Run over HTTP, including when the WebSocket closed before the seal arrived. Treat the single-use WebSocket ticket as a credential.

## Observe desktop overlays

Match `a13n.realtime.DesktopOverlayFrame` when iterating the realtime connection. Its `snapshot` carries the current annotation set: points, labels, boxes and ellipses (both `OverlayShape`), and arrows. The target, virtual cursor, and TTL can each be `None`. Session and Thread streams carry these transient snapshots as `CUSTOM` events named `a13n.desktop.overlay`; read the snapshot at `event.value["event"]["payload"]`.

## Verify a webhook delivery

```python
from a13n.webhooks import unwrap

event = unwrap(raw_request_body, request_headers, signing_secret)
```

Pass the original bytes and original Standard Webhooks headers before decoding JSON. The default timestamp tolerance is 300 seconds. The verifier accepts any matching v1 signature in a multi-signature rotation header. Use the verified `event.delivery_id` to deduplicate delivery in your application.

Schedule changes (`schedule.*`) decode as `ScheduleWebhookEvent`; occurrence changes (`schedule_occurrence.*`) decode as `OccurrenceWebhookEvent`. `budget.warning` and `budget.exceeded` decode as `BudgetWebhookEvent` with `budget` and `alert` mappings. Handle unknown event types through the event’s `raw` mapping.
