# Agents and conversations

Call `agent.run()` for a saved response, `agent.stream()` for a live preview, and `agent.submit()` to get a durable inbox handle immediately.

```python
agent = client.agents(agent_id)
chat = agent.chat()
first = await chat.run("Name two moons of Mars.")
second = await chat.run("Which one is larger?")
print(second.text)
```

## Create your first application Agent

Use an agent ID from your workspace. `async for agent in client.agents.list()` lists agents available to the current credentials. For management calls such as `client.agents.create(body=...)`, build the request model from `a13n.types`.

## Ask, then continue

`chat` binds one thread locally and is intended for sequential turns. For stateless calls, pass `thread=first.thread_id` to `agent.run()` instead. Pass `fork=run.id` to branch from a saved Run. Keep the thread ID if your application needs to continue after a restart.

## Import an existing model conversation

Use the native `client.threads.create(body=...)` operation with `a13n.types.NewThread(message_history=..., ...)` to import native model messages. The Service contract defines the accepted history format.

## Supply structured input

Accepts text or a list containing text strings, typed parts from `a13n.types`, or uploaded assets:

```python
asset = await client.assets.upload("report.pdf")
run = await agent.run(["Summarize this report.", asset])
```

## Change settings for one execution

Pass a typed `a13n.types.RunOptionsInput` as `options=`. Use `agent_revision_id=` to select a specific revision. Delivery behavior is set with `delivery=`; the default is `"steer"`. Check [execution settings](execution-and-migration.md) for the distinction between a per-turn option and saved configuration.

## Select tool discovery for an execution

Use `RunOptionsInput(overrides=AgentOverrideInput(tool_search=...))` to send a typed tool discovery override. The Service resolves effective configuration and validates policy. See [waiting and tools](waiting-and-tools.md) to answer pending requests from an application.
