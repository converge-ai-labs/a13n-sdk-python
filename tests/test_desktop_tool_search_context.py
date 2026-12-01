"""Pinned desktop, discovery and latest-generation usage boundaries (mock HTTP)."""

import pytest

from a13n.generated import models as wire
from a13n.types import AgentOverrideInput, RunOptionsInput


@pytest.mark.parametrize(
    "value",
    [
        {},
        {"config": {}},
        {"config": {"mode": "proxy"}},
        {
            "config": {
                "mode": "proxy",
                "max_results": 0,
                "max_search_bytes": 0,
                "search_name": "find",
                "call_name": "call",
            }
        },
        {
            "groups": {
                "selected": {
                    "description": "Selected sources",
                    "connections": ["con_" + "a" * 20],
                    "plugins": ["example.tools"],
                    "platform": False,
                }
            }
        },
    ],
)
def test_tool_search_round_trip_uses_one_generated_hierarchy(value: dict) -> None:
    search = wire.ToolSearch.from_dict(value)
    assert search.to_dict() == value
    if "config" in value:
        assert isinstance(search.config, wire.ToolSearchConfig)
    for model in (wire.AgentConfigInput, wire.AgentConfigOutput, wire.AgentOverrideInput, wire.AgentOverrideOutput):
        base = {"model": "model_1"} if model in (wire.AgentConfigInput, wire.AgentConfigOutput) else {}
        assert model.from_dict({**base, "tool_search": value}).to_dict() == {**base, "tool_search": value}
    assert RunOptionsInput(overrides=AgentOverrideInput(tool_search=search)).to_dict() == {
        "overrides": {"tool_search": value}
    }
