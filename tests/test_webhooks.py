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


@pytest.mark.parametrize("kind,threshold", [("warning", 80), ("exceeded", 100)])
def test_signed_budget_webhook_is_typed(monkeypatch, kind, threshold):
    monkeypatch.setattr(webhooks.time, "time", lambda: 1796107200)
    envelope = {
        "id": "dlv_fixture",
        "type": f"budget.{kind}",
        "occurred_at": "2026-12-01T12:00:00Z",
        "workspace_id": "ws_1",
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

    def unwrap(payload):
        raw = json.dumps(payload, separators=(",", ":")).encode()
        signed = b"dlv_fixture.1796107200." + raw
        signature = base64.b64encode(hmac.digest(b"sdk-vector-key", signed, hashlib.sha256)).decode()
        return webhooks.unwrap(
            raw, {**HEADERS, "Webhook-Id": "dlv_fixture", "Webhook-Signature": f"v1,{signature}"}, SECRET
        )

    event = unwrap(envelope)
    assert isinstance(event, webhooks.BudgetWebhookEvent)
    assert event.type == f"budget.{kind}" and event.delivery_id == "dlv_fixture"
    assert event.budget == envelope["budget"] and event.alert == envelope["alert"] and event.raw == envelope
    with pytest.raises(webhooks.WebhookVerificationError, match="authenticated webhook payload"):
        unwrap({**envelope, "alert": None})
    assert type(unwrap({**envelope, "type": "budget.future"})) is webhooks.WebhookEvent
