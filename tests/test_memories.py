"""Memory wire/resource regressions: path binding, CAS, mounts and record uncertainty."""

import asyncio
import json

import httpx
import pytest

from a13n import APIStatusError, Client
from a13n.generated import models as wire

FILE_PATH = "projects/计划 #1%.md"
FILE = {
    "id": "mfile_one",
    "path": FILE_PATH,
    "version": 2,
    "size": 4,
    "content": "text",
    "description": None,
    "updated_by_run_id": None,
    "updated_by_principal_id": "usr_one",
    "created_at": "2026-09-25T00:00:00Z",
    "updated_at": "2026-09-25T00:00:00Z",
}
REVISION = {
    "seq": 5,
    "path": FILE_PATH,
    "op": "update",
    "moved_path": None,
    "run_id": None,
    "tool_call_id": None,
    "principal_id": "usr_one",
    "created_at": "2026-09-25T00:00:00Z",
    "previous_content": "old",
    "content": "text",
    "hunks": ["diff"],
}


def test_record_shapes_search_body_and_no_write_replay() -> None:
    async def scenario() -> None:
        seen: list[httpx.Request] = []

        def respond(request: httpx.Request) -> httpx.Response:
            seen.append(request)
            if request.method == "DELETE":
                return httpx.Response(
                    409,
                    json={
                        "error": {
                            "code": "conflict",
                            "message": "unknown",
                            "details": {"reason": "write_unconfirmed"},
                            "request_id": "req_one",
                        }
                    },
                )
            if request.url.path.endswith("/search"):
                return httpx.Response(
                    200,
                    json={
                        "items": [{"id": "r1", "text": "note", "score": None, "updated_at": None}],
                        "next_cursor": None,
                    },
                )
            return httpx.Response(200, json={"id": "r1", "text": "changed", "score": None, "updated_at": None})

        async with Client("https://service.example", api_key="test", transport=httpx.MockTransport(respond)) as client:
            records = client.memories("mem_one").records
            found = await records.search(body=wire.MemoryRecordSearch(query="private query", limit=3))
            assert found.items[0].score is None
            await records("r1").replace(body=wire.MemoryRecordText(text="changed"))
            with pytest.raises(APIStatusError) as error:
                await records("r1").delete()
            assert error.value.details["reason"] == "write_unconfirmed"
        assert len(seen) == 3
        assert seen[0].url.query == b""
        assert json.loads(seen[0].content) == {"query": "private query", "limit": 3}
        assert all("If-Match" not in r.headers for r in seen)
        assert [r.method for r in seen] == ["POST", "PUT", "DELETE"]

    asyncio.run(scenario())


def test_session_usage_query_and_typed_page() -> None:
    from datetime import UTC, datetime

    async def scenario() -> None:
        def respond(request: httpx.Request) -> httpx.Response:
            assert request.url.path == "/api/v1/usage/sessions"
            assert request.url.params["agent_id"] == "agt_123"
            assert request.url.params["cursor"] == "next +/"
            assert request.url.params["limit"] == "7"
            return httpx.Response(
                200,
                json={
                    "items": [
                        {
                            "session_id": "ses_123",
                            "title": None,
                            "usage": {
                                "requests": 2,
                                "input_tokens": 12,
                                "output_tokens": 4,
                                "cache_read_tokens": 0,
                                "cache_hit_rate": None,
                                "cost": None,
                                "unpriced_requests": 1,
                            },
                            "runs": {"runs": 3, "average_duration_seconds": None},
                        }
                    ],
                    "next_cursor": "later",
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(respond)) as client:
            page = await client.usage.sessions.list(
                start=datetime(2026, 1, 1, tzinfo=UTC),
                end=datetime(2026, 1, 2, tzinfo=UTC),
                agent_id="agt_123",
                cursor="next +/",
                limit=7,
            )
            assert isinstance(page, wire.SessionUsagePage)
            assert page.items[0].session_id == "ses_123"
            assert page.items[0].usage.input_tokens == 12
            assert page.next_cursor == "later"

    asyncio.run(scenario())


def test_nested_memory_file_path_revision_and_conditional_replace():
    async def scenario():
        requests = []

        def handle(request):
            requests.append(request)
            if request.url.path.endswith("/restore"):
                return httpx.Response(200, json={"path": FILE_PATH, "file": FILE})
            if request.url.path.endswith("/revisions/5"):
                return httpx.Response(200, json=REVISION)
            if request.method == "PUT":
                assert json.loads(request.content) == {"content": "updated"}
                return httpx.Response(200, json={**FILE, "content": "updated", "version": 3})
            return httpx.Response(200, json=FILE, headers={"ETag": '"mfile_one:2"'})

        async with Client("https://service.example", "fixture-key", transport=httpx.MockTransport(handle)) as client:
            memory = client.memories("mem_one")
            file = memory.files(FILE_PATH)
            current = await file.read()
            assert current.etag == '"mfile_one:2"'
            raw = await client.with_raw_response.memories("mem_one").files(FILE_PATH).read()
            assert raw.headers["etag"] == current.etag
            updated = await file.replace(body=wire.MemoryFileReplace(content="updated"), if_match=current.etag)
            assert updated.etag == '"mfile_one:3"'
            assert (await memory.revisions(5).get()).previous_content == "old"
            restored = await memory.revisions(5).restore(if_match=updated.etag)
            assert restored.file is not None and restored.etag == current.etag
        assert requests[0].url.path.endswith(FILE_PATH)
        assert b"%23" in requests[0].url.raw_path and b"%25" in requests[0].url.raw_path
        assert [r.headers.get("if-match") for r in requests] == [None, None, current.etag, None, updated.etag]

    asyncio.run(scenario())
