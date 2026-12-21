"""Verify and decode Service lifecycle webhooks using the standard library."""

from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
import time
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Literal

from .errors import A13nError


class WebhookVerificationError(A13nError):
    """The delivery's signature, timestamp, or authenticated envelope is invalid."""


@dataclass(frozen=True, repr=False)
class WebhookEvent:
    delivery_id: str
    type: str
    occurred_at: str
    workspace_id: str
    raw: dict[str, Any]


@dataclass(frozen=True, repr=False)
class RunWebhookEvent(WebhookEvent):
    run: dict[str, Any]
    attempt: dict[str, Any] | None


@dataclass(frozen=True, repr=False)
class RunAttemptWebhookEvent(RunWebhookEvent):
    attempt: dict[str, Any]


@dataclass(frozen=True, repr=False)
class ScheduleWebhookEvent(WebhookEvent):
    schedule: dict[str, Any]


@dataclass(frozen=True, repr=False)
class OccurrenceWebhookEvent(WebhookEvent):
    occurrence: dict[str, Any]


@dataclass(frozen=True, repr=False)
class BudgetWebhookEvent(WebhookEvent):
    type: Literal["budget.warning", "budget.exceeded"]
    budget: dict[str, Any]
    alert: dict[str, Any]


def _valid_budget_payload(budget: object, alert: object, kind: str) -> bool:
    return (
        isinstance(budget, dict)
        and isinstance(alert, dict)
        and all(isinstance(budget.get(field), str) for field in ("id", "scope", "metric", "mode", "period", "timezone"))
        and bool(budget["id"])
        and all(budget[field] is None or isinstance(budget[field], str) for field in ("agent_id", "principal_id"))
        and (budget["reset_day"] is None or type(budget["reset_day"]) is int)
        and type(budget.get("reset_hour")) is int
        and all(
            isinstance(alert.get(field), str)
            for field in ("id", "period_start", "period_end", "limit_amount", "observed_amount")
        )
        and bool(alert["id"])
        and alert.get("kind") == kind
        and all(type(alert.get(field)) is int for field in ("threshold_percent", "unpriced_requests"))
    )


def unwrap(raw_body: bytes, headers: Mapping[str, str], secret: str, tolerance: int = 300) -> WebhookEvent:
    """Authenticate the original bytes before decoding the delivery."""
    lower = {name.lower(): value for name, value in headers.items()}
    try:
        delivery = lower["webhook-id"]
        timestamp = lower["webhook-timestamp"]
        signatures = lower["webhook-signature"].split()
        sent_at = int(timestamp)
        if not secret.startswith("whsec_") or not delivery:
            raise ValueError
        key = base64.b64decode(secret.removeprefix("whsec_"), validate=True)
        if not key:
            raise ValueError
    except (KeyError, ValueError, binascii.Error):
        raise WebhookVerificationError("Invalid webhook headers or signing secret") from None
    if abs(time.time() - sent_at) > tolerance:
        raise WebhookVerificationError("Webhook timestamp is outside the allowed tolerance")
    signed = f"{delivery}.{timestamp}.".encode() + raw_body
    expected = hmac.new(key, signed, hashlib.sha256).digest()
    matched = False
    for signature in signatures:
        version, _, encoded = signature.partition(",")
        if version != "v1":
            continue
        try:
            decoded = base64.b64decode(encoded, validate=True)
        except (ValueError, binascii.Error):
            continue
        matched |= hmac.compare_digest(expected, decoded)
    if not matched:
        raise WebhookVerificationError("Webhook signature does not match")
    try:
        raw = json.loads(raw_body)
        kind = raw["type"]
        if raw["id"] != delivery or not all(isinstance(raw[k], str) for k in ("type", "occurred_at", "workspace_id")):
            raise ValueError
        common = (delivery, kind, raw["occurred_at"], raw["workspace_id"], raw)
        family = kind.partition(".")[0]
        if family in {"run", "run_attempt"}:
            run, attempt = raw["run"], raw["attempt"]
            if not isinstance(run, dict):
                raise ValueError
            if family == "run_attempt":
                if not isinstance(attempt, dict):
                    raise ValueError
                return RunAttemptWebhookEvent(*common, run, attempt)
            if attempt is not None and not isinstance(attempt, dict):
                raise ValueError
            return RunWebhookEvent(*common, run, attempt)
        if family == "schedule" and isinstance(raw["schedule"], dict):
            return ScheduleWebhookEvent(*common, raw["schedule"])
        if family == "schedule_occurrence" and isinstance(raw["occurrence"], dict):
            return OccurrenceWebhookEvent(*common, raw["occurrence"])
        if family in {"schedule", "schedule_occurrence"}:
            raise ValueError
        if kind in {"budget.warning", "budget.exceeded"}:
            budget, alert = raw["budget"], raw["alert"]
            if not _valid_budget_payload(budget, alert, kind.removeprefix("budget.")):
                raise ValueError
            return BudgetWebhookEvent(*common, budget, alert)
        return WebhookEvent(*common)
    except (ValueError, KeyError, TypeError):
        raise WebhookVerificationError("Invalid authenticated webhook payload") from None
