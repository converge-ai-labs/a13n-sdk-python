import base64
import hashlib
import hmac
import json

import pytest

from a13n import webhooks

RAW = (
    b'{"id":"evt_123","type":"run.completed","occurred_at":"2026-12-01T12:00:00Z",'
    b'"workspace_id":"ws_1","run":{"id":"run_1"},"attempt":null}'
)
# Known HMAC-SHA256 vector cross-checked with OpenSSL.
SIGNATURE = "chrk8RPFTQJSgFc0AB2BQeDhZamt6+V+/NPOjKsaQHI="
SECRET = "whsec_" + base64.b64encode(b"sdk-vector-key").decode()
HEADERS = {
    "Webhook-Id": "evt_123",
    "Webhook-Timestamp": "1796107200",
    "Webhook-Signature": f"v2,future v1,invalid v1,{SIGNATURE} v1,old-key",
}


@pytest.fixture
def signed_unwrap(monkeypatch):
    monkeypatch.setattr(webhooks.time, "time", lambda: 1796107200)

    def unwrap(kind, **fields):
        envelope = {
            "id": "dlv_fixture",
            "type": kind,
            "occurred_at": "2026-12-01T12:00:00Z",
            "workspace_id": "ws_1",
            **fields,
        }
        raw = json.dumps(envelope, separators=(",", ":")).encode()
        signed = b"dlv_fixture.1796107200." + raw
        signature = base64.b64encode(hmac.digest(b"sdk-vector-key", signed, hashlib.sha256)).decode()
        return webhooks.unwrap(
            raw, {**HEADERS, "Webhook-Id": "dlv_fixture", "Webhook-Signature": f"v1,{signature}"}, SECRET
        )

    return unwrap


def test_standard_webhooks_vector_and_rotation_header(monkeypatch):
    monkeypatch.setattr(webhooks.time, "time", lambda: 1796107200)
    event = webhooks.unwrap(RAW, HEADERS, SECRET)
    assert isinstance(event, webhooks.RunWebhookEvent)
    assert event.delivery_id == "evt_123" and event.type == "run.completed"
    assert event.run == {"id": "run_1"} and event.attempt is None


@pytest.mark.parametrize("difference", [-301, 301])
def test_webhooks_reject_stale_or_future_delivery(monkeypatch, difference):
    monkeypatch.setattr(webhooks.time, "time", lambda: 1796107200 + difference)
    with pytest.raises(webhooks.WebhookVerificationError, match="timestamp"):
        webhooks.unwrap(RAW, HEADERS, SECRET)


def test_webhooks_authenticate_original_bytes_and_delivery_id(monkeypatch):
    monkeypatch.setattr(webhooks.time, "time", lambda: 1796107200)
    for raw, headers in ((RAW + b"\n", HEADERS), (RAW, dict(HEADERS, **{"Webhook-Id": "other"}))):
        with pytest.raises(webhooks.WebhookVerificationError, match="signature"):
            webhooks.unwrap(raw, headers, SECRET)


@pytest.mark.parametrize(
    "fields", [{"run": {}}, {"run": {}, "attempt": None, "id": "other"}], ids=["missing-attempt", "mismatched-id"]
)
def test_signed_run_webhook_requires_attempt_key_and_matching_delivery_id(signed_unwrap, fields):
    with pytest.raises(webhooks.WebhookVerificationError, match="authenticated webhook payload"):
        signed_unwrap("run.accepted", **fields)


def test_signed_run_attempt_webhook_requires_an_attempt(signed_unwrap):
    event = signed_unwrap("run_attempt.leased", run={"id": "run_1"}, attempt={"id": "att_1"})
    assert isinstance(event, webhooks.RunAttemptWebhookEvent)
    assert event.run == {"id": "run_1"} and event.attempt == {"id": "att_1"}
    for fields in ({}, {"attempt": None}, {"attempt": []}):
        with pytest.raises(webhooks.WebhookVerificationError, match="authenticated webhook payload"):
            signed_unwrap("run_attempt.leased", run={"id": "run_1"}, **fields)


def test_signed_schedule_webhook_is_typed(signed_unwrap):
    schedule = {"id": "sch_1", "state": "enabled"}
    event = signed_unwrap("schedule.enabled", schedule=schedule)
    assert isinstance(event, webhooks.ScheduleWebhookEvent)
    assert event.schedule == schedule


@pytest.mark.parametrize("status", ["submitted", "completed"])
def test_signed_schedule_occurrence_webhook_is_typed(signed_unwrap, status):
    occurrence = {"id": "occ_1", "schedule_id": "sch_1", "status": status}
    event = signed_unwrap(f"schedule_occurrence.{status}", occurrence=occurrence)
    assert isinstance(event, webhooks.OccurrenceWebhookEvent)
    assert event.type == f"schedule_occurrence.{status}" and event.occurrence == occurrence


@pytest.mark.parametrize("status", ["submitted", "completed"])
@pytest.mark.parametrize("fields", [{}, {"occurrence": None}, {"occurrence": []}], ids=["missing", "null", "list"])
def test_signed_schedule_occurrence_webhook_requires_occurrence_object(signed_unwrap, status, fields):
    with pytest.raises(webhooks.WebhookVerificationError, match="authenticated webhook payload"):
        signed_unwrap(f"schedule_occurrence.{status}", **fields)


def test_obsolete_occurrence_webhook_family_is_not_typed(signed_unwrap):
    assert type(signed_unwrap("occurrence.submitted", occurrence={"id": "occ_1"})) is webhooks.WebhookEvent


@pytest.mark.parametrize("kind,threshold", [("warning", 80), ("exceeded", 100)])
def test_signed_budget_webhook_is_typed(signed_unwrap, kind, threshold):
    fields = {
        "budget": {
            "id": "bgt_fixture",
            "scope": "workspace",
            "agent_id": None,
            "principal_id": None,
            "metric": "usd",
            "mode": "notify",
            "period": "month",
            "timezone": "UTC",
            "reset_day": 1,
            "reset_hour": 0,
        },
        "alert": {
            "id": "bal_fixture",
            "kind": kind,
            "period_start": "2026-12-01T00:00:00Z",
            "period_end": "2027-01-01T00:00:00Z",
            "threshold_percent": threshold,
            "limit_amount": "10.00",
            "observed_amount": "8.50" if kind == "warning" else "10.50",
            "unpriced_requests": 0,
        },
    }

    event = signed_unwrap(f"budget.{kind}", **fields)
    assert isinstance(event, webhooks.BudgetWebhookEvent)
    assert event.type == f"budget.{kind}" and event.delivery_id == "dlv_fixture"
    assert event.budget == event.raw["budget"] == fields["budget"]
    assert event.alert == event.raw["alert"] == fields["alert"]
    opposite = "exceeded" if kind == "warning" else "warning"
    for malformed in (
        {"budget": {}},
        {"alert": {}},
        {"alert": None},
        {"alert": {**fields["alert"], "kind": opposite}},
        {"alert": {**fields["alert"], "threshold_percent": True}},
        {"budget": {**fields["budget"], "id": ""}},
    ):
        with pytest.raises(webhooks.WebhookVerificationError, match="authenticated webhook payload"):
            signed_unwrap(f"budget.{kind}", **{**fields, **malformed})
    assert type(signed_unwrap("budget.future", **fields)) is webhooks.WebhookEvent
