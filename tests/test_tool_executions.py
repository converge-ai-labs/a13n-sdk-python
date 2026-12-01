import asyncio
import json

import httpx

from a13n import Client

EXECUTION = {
    "attempt_id": "att_1",
    "cancel_requested_at": None,
    "execution_id": "exe_1",
    "expires_at": None,
    "first_delivered_at": None,
    "run_id": "run_1",
    "thread_id": "thr_1",
    "tool_call_id": "call_1",
    "tool_name": "review",
    "external_kind": "external",
}


def test_external_and_mcp_responses_are_independent_of_blocking_resume():
    async def scenario():
        posts = []

        def handle(request):
            path = request.url.path
            if request.method == "GET":
                assert path == "/api/v1/threads/thr_1/tool-executions"
                assert request.url.params["kind"] == "external" and request.url.params["active"] == "true"
                return httpx.Response(200, json={"items": [EXECUTION], "next_cursor": None})
            body = json.loads(request.content)
            posts.append((path, body))
            assert "idempotency-key" not in request.headers
            if path.endswith("/respond"):
                return httpx.Response(200, json={**EXECUTION, "status": body["status"]})
            return httpx.Response(204)

        async with Client("https://service.example", "fixture-key", transport=httpx.MockTransport(handle)) as client:
            executions = client.threads("thr_1").tool_executions
            listed = await executions.list(active=True, kind="external")
            target = executions(listed.items[0].execution_id)
            assert (await target.succeed({"ok": False})).status == "succeeded"
            assert (await target.fail("tool failed")).status == "failed"
            mcp = client.runs("run_1").mcp_inputs("req_1")
            await mcp.accept({"value": 0})
            await mcp.decline()
            await mcp.cancel()
        external_path = "/api/v1/threads/thr_1/tool-executions/exe_1/respond"
        mcp_path = "/api/v1/runs/run_1/mcp-inputs/req_1/response"
        assert posts == [
            (external_path, {"status": "succeeded", "value": {"ok": False}}),
            (external_path, {"status": "failed", "error": "tool failed"}),
            (mcp_path, {"action": "accept", "content": {"value": 0}}),
            (mcp_path, {"action": "decline"}),
            (mcp_path, {"action": "cancel"}),
        ]

    asyncio.run(scenario())
