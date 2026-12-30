# a13n Python SDK

Use `a13n`, the async Python SDK for [Agent Foundation (a13n)](https://a13n.dev/) Service, to run agents and work with Service resources. See the [Service SDK guide](https://a13n.dev/docs/a13n-service/sdks/) for setup and integration examples.

The examples below target SDK and Service version `1.0.0`. The SDK requires Python 3.13 or newer.

## Quick start

Install with `pip install a13n`. Set `A13N_SERVICE_URL` to your Service base URL, `A13N_API_KEY` to a workspace API key, and `A13N_AGENT` to an agent ID available in that workspace.

```python
import asyncio
import os
from a13n import Client


async def main():
    async with Client() as client:
        run = await client.agents(os.environ["A13N_AGENT"]).run("Say hello.")
        print(run.text)


asyncio.run(main())
```

## Continue the conversation

Inside the client context, use `chat = client.agents(agent_id).chat()` and call `await chat.run(prompt)` for each turn. Pass `thread=thread_id` to continue an existing conversation. Save `run.thread_id` if you need to reopen it later.

## Stream progress

```python
async with client.agents(agent_id).stream("Summarize the project.") as stream:
    async for text in stream.text_stream:
        print(text, end="", flush=True)
    run = await stream.result()
```

The stream previews live text; `run.text` comes from the saved Run. Use `agent.submit()` to save an inbox receipt before waiting or to hand off waiting to another process.

## Native Service API

Resource collections live directly on `Client`. Call a collection with an ID to select a resource. Access optional wire evidence from `client.with_raw_response`.

```python
async for agent in client.agents.list():
    print(agent.id)
response = await client.with_raw_response.agents(agent_id).get()
print(response.status_code, response.request_id, response.parsed)
```

## Next steps

- [Python SDK guide](docs/README.md)
- [Execution settings and migration to 1.0.0](docs/execution-and-migration.md)
- [Periodic budgets](docs/resources.md#manage-periodic-budgets)
- [Development and validation](CONTRIBUTING.md)
