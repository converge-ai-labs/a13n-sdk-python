"""Opt-in basic streaming and asset check against a configured Service."""

import asyncio
import json
import os

from a13n import Client


async def main() -> None:
    payload = b"Python SDK binary integration\n" * 10000
    async with Client(ca_bundle=os.getenv("A13N_CA_BUNDLE")) as client:
        agents = await client.agents.list(limit=10)
        agent = client.agents(os.environ["A13N_AGENT"])
        async with agent.stream("Python SDK integration check.") as stream:
            frames = [event async for event in stream]
            run = await stream.result()
        display = await client.runs(run.id).items.get()
        asset = await client.assets.upload(payload, filename="sdk-integration.txt")
        received = await client.with_raw_response.assets(asset.id).content.get()
        if received.content != payload or run.status != "completed":
            raise RuntimeError("Asset content mismatch or Run did not complete")
        print(
            json.dumps(
                {
                    "run_id": run.id,
                    "thread_id": run.thread_id,
                    "status": run.status,
                    "item_count": len(display.items),
                    "finite_frame_count": len(frames),
                    "asset_id": asset.id,
                    "binary_bytes": len(received.content),
                    "agents_on_page": len(agents.items),
                }
            )
        )


if __name__ == "__main__":
    asyncio.run(main())
