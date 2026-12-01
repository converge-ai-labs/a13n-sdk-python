"""Contract refresh regressions for request context and catalog/navigation APIs."""

import asyncio
import json

import httpx
import pytest

from a13n import Client
from a13n.generated import models as wire
from a13n.generated.types import OMIT
from a13n.types import RunOptionsInput
from tests.test_interaction import submitted


@pytest.mark.parametrize("context", [OMIT, None, {}, {"headers": {}}, {"headers": {"X-Tenant": "demo"}}])
def test_request_context_is_explicit_body_data(context):
    expected = {} if context is OMIT else {"context": context}
    assert RunOptionsInput(context=context).to_dict() == expected

    async def scenario():
        def respond(request):
            assert request.headers["authorization"] == "Bearer transport-only"
            assert json.loads(request.content)["options"] == expected
            return httpx.Response(201, json=submitted())

        async with Client(
            "https://service.test", api_key="transport-only", transport=httpx.MockTransport(respond)
        ) as client:
            await client.agents("agt_1").submit("hello", options=RunOptionsInput(context=context))
            await client.agents("agt_1").submit("hello", thread="thr_1", options=RunOptionsInput(context=context))

    asyncio.run(scenario())


def test_new_models_preserve_required_nullable_and_arbitrary_json():
    assert wire.UsageSummary.from_dict({"models": []}).to_dict() == {"models": []}
    for model in (wire.RunUsagePage, wire.MemberUsagePage, wire.ThreadNavigationPage):
        assert model.from_dict({"items": [], "next_cursor": None}).to_dict() == {"items": [], "next_cursor": None}
        with pytest.raises(KeyError):
            model.from_dict({"items": []})
    plugin = {
        "plugin_key": "example",
        "display_name": "Example",
        "description": "Example plugin",
        "config_schema": None,
        "distribution_name": None,
        "distribution_version": None,
    }
    assert wire.PluginType.from_dict(plugin).to_dict() == plugin
    for key in ("config_schema", "distribution_name", "distribution_version"):
        with pytest.raises(KeyError):
            wire.PluginType.from_dict({k: v for k, v in plugin.items() if k != key})
    result = {"result": {"nested": [None, False, 0, "é", {"large": 9007199254740993}]}}
    assert wire.AppToolResult.from_dict(result).to_dict() == result
    assert wire.RequestContext.from_dict({}).to_dict() == {}
    assert wire.BackgroundCompactionPolicy.from_dict({"enabled": False, "blocking_threshold": 0.95}).to_dict() == {
        "enabled": False,
        "blocking_threshold": 0.95,
    }
