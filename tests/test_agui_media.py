"""Service envelopes retain native AG-UI 1.0 media and inline-child attribution."""

import asyncio

import httpx

from a13n import Client
from tests.test_interaction import run_view

EVENTS = [
    {"type": "RUN_STARTED", "threadId": "harness-thread", "runId": "harness-root", "protocolVersion": "1.0"},
    {"type": "SUBAGENT_STARTED", "subagentRunId": "child", "name": "reviewer", "parentToolCallId": "call"},
    {"type": "TEXT_MESSAGE_CONTENT", "messageId": "same", "delta": "child", "subagentRunId": "child"},
    {"type": "TEXT_MESSAGE_CONTENT", "messageId": "same", "delta": "root"},
    {
        "type": "TOOL_CALL_RESULT",
        "messageId": "tool",
        "toolCallId": "call",
        "role": "tool",
        "subagentRunId": "child",
        "content": [
            {"type": "text", "text": "Result"},
            {
                "type": "image",
                "source": {"type": "url", "value": "https://media.example/image.png", "mimeType": "image/png"},
            },
            {
                "type": "video",
                "source": {"type": "url", "value": "https://media.example/video.mp4", "mimeType": "video/mp4"},
            },
            {"type": "audio", "source": {"type": "file", "value": "provider-file", "provider": "native"}},
            {
                "type": "image",
                "source": {"type": "url", "value": "https://media.example/image.png", "mimeType": "image/png"},
            },
        ],
    },
    {"type": "CUSTOM", "name": "example.future", "value": None, "subagentRunId": "child"},
    {
        "type": "CUSTOM",
        "name": "a13n.input.media",
        "metadata": {"display": False, "media": True},
        "value": {
            "run_id": "child",
            "event": {"content": {"kind": "video-url", "url": "https://media.example/video.mp4"}},
        },
        "subagentRunId": "child",
    },
    {"type": "SUBAGENT_FINISHED", "subagentRunId": "child", "outcome": {"type": "success"}},
]


def test_saved_items_preserve_structured_result_parts_and_child_attribution() -> None:
    async def scenario() -> None:
        parts = EVENTS[4]["content"]
        content = {"toolCallId": "call", "subagentRunId": "child", "result_parts": parts}
        item = {
            "id": "itm_child",
            "ordinal": 1,
            "kind": "tool_call",
            "state": "completed",
            "content": content,
            "first_stream_id": "1-1",
            "last_stream_id": "1-2",
            "started_at": "2026-10-01T00:00:00Z",
        }

        def handle(request: httpx.Request) -> httpx.Response:
            assert request.url.path == "/api/v1/runs/run_1/items"
            return httpx.Response(
                200,
                json={
                    "run": run_view(status="completed"),
                    "complete": True,
                    "items": [item],
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            saved = await client.runs("run_1").items.get()
        assert saved.items[0].content.to_dict() == content
        assert saved.items[0].content.to_dict()["result_parts"] == parts

    asyncio.run(scenario())
