import base64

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
