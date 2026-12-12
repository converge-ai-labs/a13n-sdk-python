"""Native shared-memory, computer, provider and execution contracts."""

import pytest

from a13n.generated import models as wire
from a13n.types import AgentOverrideInput, RunOptionsInput

METRICS = {"time_to_first_chunk_seconds": None, "request_duration_seconds": 0, "output_tokens_per_second": None}


def test_public_overrides_reject_retired_platform_settings():
    with pytest.raises(TypeError):
        AgentOverrideInput(platform_tools={})
    assert RunOptionsInput(overrides=AgentOverrideInput(builtin_skills=[])).to_dict() == {
        "overrides": {"builtin_skills": []}
    }
    assert RunOptionsInput(overrides=AgentOverrideInput(builtin_skills=None)).to_dict() == {
        "overrides": {"builtin_skills": None}
    }


@pytest.mark.parametrize("trigger", [{"type": "any_change"}, {"type": "change_count", "count": 1}])
def test_memory_settings_policies_and_native_nulls_round_trip(trigger):
    memory = {"enabled": False, "spaces": [{"name": "notes", "space_id": "msp_1", "access": "read"}]}
    assert wire.SessionMemorySettings.from_dict(memory).to_dict() == memory
    assert wire.SessionCreate.from_dict({"memory": memory, "labels": {}}).to_dict() == {"memory": memory, "labels": {}}
    assert wire.SessionUpdate.from_dict({"memory": memory}).to_dict() == {"memory": memory}
    assert wire.SessionUpdate.from_dict({"memory": memory, "labels": {}}).to_dict() == {
        "memory": memory,
        "labels": {},
    }
    policy = {"enabled": False, "check_interval_seconds": 30, "cooldown_seconds": 0, "model": None, "trigger": trigger}
    assert wire.OrganizationPolicy.from_dict(policy).to_dict() == policy
    assert wire.AgentConfigInput.from_dict({"model": "live", "memory": memory}).to_dict() == {
        "model": "live",
        "memory": memory,
    }


def test_required_nullable_usage_metrics_and_per_run_summary():
    model = {
        "model": None,
        "requests": 0,
        "unpriced_requests": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
        "cost": None,
        "average_time_to_first_chunk_seconds": None,
        "output_tokens_per_second": 0,
    }
    summary = {"models": [model]}
    runs = {
        "items": [{"run_id": "run_1", "thread_id": "thr_1", "run_number": 42, "models": [model]}],
        "next_cursor": None,
    }
    assert wire.UsageSummary.from_dict(summary).to_dict() == summary
    assert wire.RunUsagePage.from_dict(runs).to_dict() == runs
    assert wire.UsageSummary.from_dict({"models": []}).to_dict() == {"models": []}
    assert wire.ModelRequestMetrics.from_dict(METRICS).to_dict() == METRICS
    with pytest.raises(KeyError):
        wire.ModelUsage.from_dict({k: v for k, v in model.items() if k != "average_time_to_first_chunk_seconds"})
    with pytest.raises(KeyError):
        wire.RunUsagePage.from_dict({"items": []})
