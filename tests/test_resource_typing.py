import json
import subprocess
import sys
from pathlib import Path


def run_pyright(path: Path) -> dict:
    config = path.with_name("pyrightconfig.json")
    config.write_text(json.dumps({"include": [path.name], "extraPaths": [str(Path(__file__).resolve().parents[1])]}))
    result = subprocess.run(
        [sys.executable, "-m", "pyright", "--pythonpath", sys.executable, "--outputjson", "--project", str(config)],
        capture_output=True,
        text=True,
        check=False,
    )
    return {**json.loads(result.stdout), "returncode": result.returncode}


def test_public_typing_accepts_resources_and_interactions(tmp_path: Path) -> None:
    source = tmp_path / "public.py"
    source.write_text("""
from a13n import Approve, Client, RawResponse
from a13n.events import TextMessageContent
from a13n.types import Agent, ItemPage, Run, RunItems

async def use(client: Client) -> None:
    agent = client.agents("agt_1")
    saved: Agent = await agent.get()
    raw: RawResponse[Agent] = await client.with_raw_response.agents(saved.id).get()
    async for row in client.agents.list():
        print(row.id)
    run: Run = await agent.chat().run("hello")
    items: RunItems | ItemPage = await client.runs(run.id).items.get(after=0)
    successor = await client.runs(run.id).resume({"approval": Approve()})
    async with successor.stream() as stream:
        async for event in stream:
            if isinstance(event, TextMessageContent):
                print(event.delta)
    await client.threads(run.thread_id).tool_executions.list(kind="external")
    await client.memories("mem").files("notes/a.md").read()
""")
    report = run_pyright(source)
    assert report["returncode"] == 0, report["generalDiagnostics"]


def test_public_typing_rejects_removed_facade_and_wrong_arguments(tmp_path: Path) -> None:
    source = tmp_path / "unsupported.py"
    source.write_text("""
from a13n import Client

async def use(client: Client) -> None:
    await client.api.agents.list()
    await client.runs("run").items.list()
    await client.runs("run").items.get(cursor="cursor")
    await client.memories("mem").files("file").replace(body={})
    await client.agents("agt").get(x_workspace_id="workspace")
""")
    report = run_pyright(source)
    assert report["returncode"] == 1
    assert {item["range"]["start"]["line"] for item in report["generalDiagnostics"]} == set(range(4, 9))
