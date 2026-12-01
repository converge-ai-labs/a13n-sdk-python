"""Wire regression coverage for the current Service contract."""

from a13n.generated import models as wire
from a13n.generated.types import OMIT
from tests.test_interaction import run_view


def test_run_finding_analysis_id_absent_null_and_string_round_trip():
    for value in (OMIT, None, "ana_1"):
        raw = run_view(status="completed")
        if value is not OMIT:
            raw["finding_analysis_id"] = value
        parsed = wire.Run.from_dict(raw)
        if value is OMIT:
            assert parsed.finding_analysis_id is OMIT
        else:
            assert parsed.finding_analysis_id == value
        assert ("finding_analysis_id" in parsed.to_dict()) == (value is not OMIT)
        if value is not OMIT:
            assert parsed.to_dict()["finding_analysis_id"] == value


def test_fresh_schedule_invocation_retains_initial_resources() -> None:
    from a13n.generated import models as wire

    value = {
        "agent_id": "agt_123",
        "agent_revision_id": None,
        "payload": {"content": [{"type": "text", "text": "hello"}]},
        "browser_binding": {"browser_id": "brw_123", "tab_access": "global"},
        "environments": [{"environment_id": "env_123", "name": "work"}],
        "memories": [{"memory_id": "mem_123", "name": "notes", "access": "read"}],
    }
    for model in (wire.ScheduleInvocationInput, wire.ScheduleInvocationInput):
        encoded = model.from_dict(value).to_dict()
        assert encoded["browser_binding"] == value["browser_binding"]
        assert encoded["environments"] == value["environments"]
        assert encoded["memories"] == value["memories"]
