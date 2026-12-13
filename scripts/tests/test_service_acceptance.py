import asyncio
import importlib.util
import sys
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("service_acceptance", Path(__file__).parents[1] / "service_acceptance.py")
assert SPEC is not None and SPEC.loader is not None
service_acceptance = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = service_acceptance
SPEC.loader.exec_module(service_acceptance)


FIXTURE_ENV = (
    "A13N_SERVICE_URL",
    "A13N_API_KEY",
    "A13N_AGENT",
    "A13N_CLIENT_TOOL_AGENT",
    "A13N_ASYNC_TOOL_AGENT",
    "A13N_LOGIN_CREDENTIALS_FILE",
)


@pytest.mark.parametrize("missing", FIXTURE_ENV)
def test_acceptance_requires_explicit_fixture_environment(monkeypatch, missing):
    for name in FIXTURE_ENV:
        monkeypatch.setenv(name, "fixture")
    monkeypatch.delenv(missing)
    with pytest.raises(RuntimeError, match=missing):
        asyncio.run(service_acceptance.verify())


@pytest.mark.parametrize(
    ("preview", "status"), [("", "not_observed"), ("Hello", "partial"), (service_acceptance.HELLO, "complete")]
)
def test_preview_status_does_not_require_complete_live_output(preview, status):
    assert service_acceptance.preview_status(preview) == status


def test_preview_status_rejects_nonprefix_output():
    with pytest.raises(AssertionError, match="not a prefix"):
        service_acceptance.preview_status("elsewhere")
