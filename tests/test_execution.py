"""Execution choices survive authored and generated request boundaries."""

import asyncio
import json

import httpx
import pytest

from a13n import Client
from a13n.generated import models as wire
from a13n.generated.types import OMIT
from a13n.types import ExecutionOverride, RunOptionsInput, ToolExecutionOverride
from tests.test_interaction import submitted, thread_view


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (OMIT, {}),
        (None, {"execution": None}),
        (ExecutionOverride(), {"execution": {}}),
        (ExecutionOverride(environment=None), {"execution": {"environment": None}}),
        (ExecutionOverride(environment={}), {"execution": {"environment": {}}}),
        (
            ExecutionOverride(
                tools=ToolExecutionOverride(mode="auto", foreground_wait_seconds=0),
                steering="boundary",
                environment={"APP_ENV": "test", "EMPTY": ""},
            ),
            {
                "execution": {
                    "tools": {"mode": "auto", "foreground_wait_seconds": 0},
                    "steering": "boundary",
                    "environment": {"APP_ENV": "test", "EMPTY": ""},
                }
            },
        ),
    ],
)
def test_execution_wire_presence(value, expected) -> None:
    async def scenario() -> None:
        requests = []

        def handle(request: httpx.Request) -> httpx.Response:
            body = json.loads(request.content)
            requests.append(body)
            if request.method == "PATCH":
                assert request.headers["if-match"] == '"v1"'
                return httpx.Response(200, json=thread_view())
            return httpx.Response(201, json=submitted())

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            await client.agents("agt_1").submit("x", options=RunOptionsInput(execution=value))
            await client.agents("agt_1").submit("x", thread="thr_1", options=RunOptionsInput(execution=value))
            await client.threads("thr_1").update(body=wire.ThreadUpdate.from_dict(expected), if_match='"v1"')
        assert {k: v for k, v in requests[0].items() if k == "execution"} == {}
        assert requests[0]["options"] == expected
        assert "execution" not in requests[1]
        assert requests[1]["options"] == expected
        assert requests[2] == expected

    asyncio.run(scenario())


def test_agent_execution_and_recipe_environment_are_typed() -> None:
    config = wire.AgentConfigInput.from_dict({"model": "test", "execution": {"environment": {"APP_ENV": "agent"}}})
    assert config.execution.environment.to_dict() == {"APP_ENV": "agent"}
    assert RunOptionsInput(
        execution=ExecutionOverride(tools=ToolExecutionOverride(mode="inline"), steering="immediate")
    ).to_dict() == {"execution": {"tools": {"mode": "inline"}, "steering": "immediate"}}
