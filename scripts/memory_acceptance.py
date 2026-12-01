"""Installed-SDK memory acceptance on an existing disposable HTTPS Service.

Requires the ordinary acceptance environment plus A13N_MEMORY_PROVIDER,
an accessible mem0_oss provider. Never run on production.
The caller owns fixture lifecycle. No external cloud-provider claim is made.
"""

from __future__ import annotations

import asyncio
import json
import os
from typing import Any
from uuid import uuid4

from a13n import Client, PreconditionFailedError
from a13n import types as wire


def required(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} is required")
    return value


def etag(result: Any) -> str:
    assert result.etag
    return result.etag


async def main() -> None:
    async with Client(
        required("A13N_SERVICE_URL"), required("A13N_API_KEY"), ca_bundle=os.getenv("A13N_CA_BUNDLE")
    ) as client:
        provider = client.providers.memories(required("A13N_MEMORY_PROVIDER"))
        assert (await provider.get()).type_ == "mem0_oss"
        assert (await provider.test()).status == wire.ProviderTestStatus.SUCCEEDED
        assert required("A13N_MEMORY_PROVIDER") in [p.id async for p in client.providers.memories.list()]
        assert (await client.auth.configuration.get()).initialized
        assert (await client.with_raw_response.health()).status_code == 200
        assert (await client.with_raw_response.ready()).status_code == 200

        key = f"py-memory-{uuid4().hex}"
        created = await client.memories.create(body=wire.MemoryCreate(name=key))
        memory_id = created.id
        memory = client.memories(memory_id)
        updated = await memory.update(body=wire.MemoryUpdate(name="SDK file memory"), if_match=etag(created))
        assert updated.name == "SDK file memory"
        assert memory_id in [item.id async for item in client.memories.list()]
        path = "projects/计划 #1%.md"
        file = memory.files(path)
        first = await memory.files.create(body=wire.MemoryFileCreate(path=path, content="first"))
        assert (await file.read()).content == "first"
        await file.replace(body=wire.MemoryFileReplace(content="second"), if_match=etag(first))
        try:
            await file.replace(body=wire.MemoryFileReplace(content="stale"), if_match=etag(first))
        except PreconditionFailedError:
            pass
        else:
            raise AssertionError("A stale file ETag was accepted")
        revisions = [item async for item in memory.revisions.list(path=path, limit=1)]
        original = next(item.seq for item in revisions if item.op == wire.MemoryRevisionOp.CREATE)
        assert (await memory.revisions(original).get()).content == "first"
        current = await file.read()
        moved_path = "archive/计划.md"
        moved = await memory.files.move(
            body=wire.MemoryFileMove(source=path, destination=moved_path), if_match=etag(current)
        )
        assert moved.path == moved_path
        assert [item.path async for item in memory.files.list(limit=1)] == [moved_path]
        await memory.files(moved_path).delete(if_match=etag(moved))
        changed = next(item.seq for item in revisions if item.op == wire.MemoryRevisionOp.UPDATE)
        restored = await memory.revisions(changed).restore()
        assert restored.file is not None and restored.file.content == "first"
        # Restore undoes a change: restoring the creation removes the current file.
        undone = await memory.revisions(original).restore(if_match=etag(await file.read()))
        assert undone.file is None
        assert (await memory.revisions(changed).restore()).file is not None

        mounts = [wire.MemoryMount(name="notes", memory_id=memory_id, access=wire.MemoryAccess.READ)]
        submitted_receipt = await client.threads.create(
            body=wire.NewThread(
                agent_id=required("A13N_AGENT"),
                memories=mounts,
                payload=wire.MessagePayload(content=[wire.TextPart(type_="text", text="Memory SDK acceptance.")]),
            ),
            idempotency_key=key,
        )
        assert submitted_receipt.run is not None
        thread = client.threads(submitted_receipt.thread.id)
        run = client.runs(submitted_receipt.run.id)
        assert (await run.result(timeout=60, poll_interval=0.1)).status == wire.RunStatus.COMPLETED
        state = await thread.get()
        mounted = await thread.memories("notes").update(
            body=wire.MemoryMountUpdate(access=wire.MemoryAccess.WRITE), if_match=etag(state)
        )
        view = await run.get()
        assert isinstance(view, wire.Run) and view.memory_mounts[0].access == wire.MemoryAccess.READ
        removed = await thread.memories("notes").delete(if_match=etag(mounted))
        extra = await thread.memories.create(
            body=wire.MemoryMount(name="extra", memory_id=memory_id, access=wire.MemoryAccess.READ),
            if_match=etag(removed),
        )
        assert len((await thread.memories.list()).items) == 1
        await thread.memories("extra").delete(if_match=etag(extra))

        record_created = await client.memories.create(
            body=wire.MemoryCreate(
                name=f"{key}-records", type_="mem0_oss", provider_id=required("A13N_MEMORY_PROVIDER")
            )
        )
        records_memory = client.memories(record_created.id)
        record = await records_memory.records.create(body=wire.MemoryRecordText(text="prefers tea"))
        await records_memory.records(record.id).replace(body=wire.MemoryRecordText(text="prefers coffee"))
        found = await records_memory.records.search(body=wire.MemoryRecordSearch(query="coffee", limit=3))
        assert any(item.id == record.id and item.text == "prefers coffee" for item in found.items)
        assert record.id in [item.id async for item in records_memory.records.list(limit=1)]
        await records_memory.records(record.id).delete()
        assert not (await records_memory.records.list()).items
        await records_memory.delete(if_match=etag(await records_memory.get()))
        assert (await memory.revisions.delete(path=moved_path)).purged > 0
        await memory.delete(if_match=etag(await memory.get()))
        print(
            json.dumps(
                {
                    "memory_acceptance": "passed",
                    "sdk": "python",
                    "file_cas": True,
                    "numeric_revision_restore": True,
                    "frozen_run_mounts": True,
                    "record_crud_search": True,
                    "provider_test": "fixture",
                }
            )
        )


if __name__ == "__main__":
    asyncio.run(main())
