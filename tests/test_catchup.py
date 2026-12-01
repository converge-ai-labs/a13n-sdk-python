"""Native Service catch-up: saved content, provenance, findings and explicit resume."""

import pytest

from a13n.generated import models as wire
from a13n.generated.types import OMIT
from a13n.types import AgentOverride, RunOptions
from tests.test_interaction import NOW
from tests.test_run_items import continuation, display_item

SOURCE = {
    "kind": "file",
    "memory": "notes",
    "status": "changes",
    "memory_id": None,
    "cursor": None,
    "records": [{"id": "record", "sha256": "digest"}],
    "files": [{"path": "计划.md", "sha256": "digest", "bytes": 0, "truncated": False}],
    "sources_truncated": False,
}


@pytest.mark.parametrize(
    "sync",
    [OMIT, None, {"mode": "shared", "overwrite": False, "cleanup": False}, {"mode": "isolated", "cache_count": 0}],
)
def test_override_policy_omission_null_false_and_complete_field_coverage(sync) -> None:
    options = RunOptions(overrides=AgentOverride(lazy_environment=False, skill_sync=sync))
    expected = {"lazy_environment": False}
    if sync is not OMIT:
        expected["skill_sync"] = sync
    assert options.to_dict() == {"overrides": expected}
    assert RunOptions(overrides=AgentOverride()).to_dict() == {"overrides": {}}
    assert RunOptions(overrides=AgentOverride(lazy_environment=None)).to_dict() == {
        "overrides": {"lazy_environment": None}
    }


def test_saved_content_references_and_memory_provenance_round_trip_without_expansion() -> None:
    item = display_item(1)
    item["content"]["memory_sources"] = [SOURCE]
    item.update(
        content_refs={
            "text": {"id": "cnt_1", "size_bytes": 0, "media_type": "text/plain", "preview": "", "truncated": False}
        },
    )
    assert wire.Item.from_dict(item).to_dict() == item
    state = continuation()
    state["memory_sources"] = {"itm_1": [SOURCE]}
    assert wire.DisplayContinuation.from_dict(state).to_dict() == state
    provenance = {
        "content_matches": False,
        "created": None,
        "last_write": {
            "principal_id": None,
            "principal_name": None,
            "run_id": "run_1",
            "attempt_id": None,
            "tool_call_id": None,
            "confirmed_at": NOW.replace("Z", "+00:00"),
        },
    }
    record = {"id": "rec_1", "text": "saved", "provenance": provenance}
    assert wire.MemoryRecordView.from_dict(record).to_dict() == record
    assert wire.MemoryRecordView.from_dict({"id": "rec_1", "text": "saved", "provenance": None}).provenance is None
    assert wire.MemoryRecordView.from_dict({"id": "rec_1", "text": "saved"}).provenance is OMIT
    assert wire.ProviderModel.from_dict(
        {"slug": "choice", "display_name": "Choice", "characteristics": None}
    ).to_dict() == {"slug": "choice", "display_name": "Choice", "characteristics": None}
