import asyncio
from io import BytesIO

import httpx
import pytest

from a13n import APIStatusError, Client
from a13n.generated import models as wire
from a13n.generated.types import OMIT, File


def test_generated_history_and_resume_wire_roundtrip() -> None:
    native_history = [
        {"kind": "request", "parts": [{"part_kind": "user-prompt", "content": "Prior"}], "metadata": {"origin": "app"}},
        {"kind": "response", "parts": [{"part_kind": "text", "content": "Seen"}], "model_name": "prior-model"},
    ]
    create = wire.NewThread.from_dict(
        {
            "agent_id": "agt_1",
            "input": {"content": [{"type": "text", "text": "Now"}]},
            "message_history": native_history,
        }
    )
    assert create.to_dict()["message_history"] == native_history
    assert "message_history" not in wire.NewThread(agent_id="agt_1", input_=create.input_).to_dict()

    batch = {
        "approvals": {"approval_1": {"action": "approve"}},
        "calls": {"call_1": {"status": "returned", "value": {"answers": {"Choose": "A"}}}},
        "input": {"content": [{"type": "asset", "asset_id": "ast_1"}]},
    }
    assert wire.Resume.from_dict(batch).to_dict() == batch
    assert wire.Resume.from_dict({"approvals": {}, "calls": {}}).to_dict() == {"approvals": {}, "calls": {}}
    assert wire.Resume.from_dict({"approvals": {}, "calls": {}, "input": None}).to_dict()["input"] is None


def test_generated_occurrence_status_rejects_empty_strings() -> None:
    with pytest.raises(ValueError):
        wire.OccurrenceStatus("")


def test_generated_request_omission_and_explicit_null() -> None:
    absent = wire.Message(agent_id="agt_1", input_=wire.MessagePayload(content=[wire.TextPart(text="x", type_="text")]))
    explicit_null = wire.Message(agent_id="agt_1", input_=absent.input_, agent_revision_id=None)
    assert "agent_revision_id" not in absent.to_dict()
    assert explicit_null.to_dict()["agent_revision_id"] is None
    assert absent.options is OMIT
    assert "secret" not in repr(absent)


@pytest.mark.parametrize("model", [wire.ModelPriceRuleInput, wire.ModelPriceRuleInput])
def test_model_price_rule_selectors_preserve_omission_null_and_values(
    model: type[wire.ModelPriceRuleInput] | type[wire.ModelPriceRuleInput],
) -> None:
    absent = model(prices=[], rule_id="default")
    assert absent.max_input_tokens is OMIT
    assert absent.service_tier is OMIT
    assert absent.to_dict() == {"prices": [], "rule_id": "default"}
    for selectors in (
        {"max_input_tokens": None, "service_tier": None},
        {"max_input_tokens": 128_000, "service_tier": "priority"},
    ):
        payload = {**absent.to_dict(), **selectors}
        parsed = model.from_dict(payload)
        assert parsed.max_input_tokens == selectors["max_input_tokens"]
        assert parsed.service_tier == selectors["service_tier"]
        assert parsed.to_dict() == payload


@pytest.mark.parametrize("model", [wire.MediaProfileOverrideInput, wire.MediaProfileOverrideOutput])
@pytest.mark.parametrize("media_types", [None, ["audio/mp3"]])
def test_media_profile_override_round_trips_nullable_media_types(
    model: type[wire.MediaProfileOverrideInput] | type[wire.MediaProfileOverrideOutput],
    media_types: list[str] | None,
) -> None:
    assert model().to_dict() == {}
    payload = {
        "supported_audio_media_types": media_types,
        "supported_document_media_types": media_types,
        "supported_image_media_types": media_types,
        "supported_video_media_types": media_types,
    }
    parsed = model.from_dict(payload)
    assert parsed.supported_audio_media_types == media_types
    assert parsed.supported_document_media_types == media_types
    assert parsed.supported_image_media_types == media_types
    assert parsed.supported_video_media_types == media_types
    assert parsed.to_dict() == payload


@pytest.mark.parametrize("model", [wire.UsageLimitsInput, wire.UsageLimitsOutput])
def test_usage_limits_preserve_v1_extra_property_mapping(
    model: type[wire.UsageLimitsInput] | type[wire.UsageLimitsOutput],
) -> None:
    payload = {"request_limit": 6, "future_limit": {"value": 2}}
    parsed = model.from_dict(payload)
    assert parsed.additional_properties == {"future_limit": {"value": 2}}
    assert parsed.additional_keys == ["future_limit"]
    assert "future_limit" in parsed and parsed["future_limit"] == {"value": 2}
    assert parsed.to_dict() == payload
    parsed["future_limit"] = 3
    assert parsed.to_dict() == {**payload, "future_limit": 3}
    del parsed["future_limit"]
    assert "future_limit" not in parsed and parsed.to_dict() == {"request_limit": 6}


def test_binary_upload_does_not_expose_secret_in_generated_repr() -> None:
    body = wire.UploadCreate(file=File(payload=BytesIO(b"private-upload"), file_name="private.txt"))
    assert "private-upload" not in repr(body)


@pytest.mark.parametrize("model", [wire.ModelConfigInput, wire.ModelConfigOutput])
def test_native_model_settings_preserve_arbitrary_json_and_omission(
    model: type[wire.ModelConfigInput] | type[wire.ModelConfigOutput],
) -> None:
    settings = {
        "provider_option": {"flags": [True, False, None], "limit": 0, "ratio": 0.25},
        "seed": None,
        "extra": "value",
    }
    payload = {"model_name": "test", "model_api": "test.model", "settings": settings}
    parsed = model.from_dict(payload)
    assert isinstance(parsed.settings, (wire.ModelConfigInputSettings, wire.ModelConfigOutputSettings))
    assert parsed.settings.to_dict() == settings
    assert parsed.to_dict() == payload
    absent = model(model_name="test", model_api="test.model")
    assert absent.settings is OMIT and "settings" not in absent.to_dict()


def test_model_settings_reach_native_request_without_filtering() -> None:
    import json

    async def scenario() -> None:
        body = wire.ModelCreate(
            config=wire.ModelConfigInput(
                model_name="test",
                model_api="test.model",
                settings=wire.ModelConfigInputSettings.from_dict(
                    {"vendor": {"nested": [None, False, 0]}, "temperature": 0}
                ),
            ),
            name="Configured model",
            provider_id="mpr_1",
        )

        def handle(request: httpx.Request) -> httpx.Response:
            assert request.method == "POST" and request.url.path == "/api/v1/models"
            assert json.loads(request.content) == body.to_dict()
            return httpx.Response(
                400,
                json={
                    "error": {
                        "code": "invalid_argument",
                        "message": "Provider rejected settings",
                        "details": {},
                        "request_id": "req_1",
                    }
                },
            )

        async with Client.public("https://service.example", transport=httpx.MockTransport(handle)) as client:
            with pytest.raises(APIStatusError, match="Provider rejected settings"):
                await client.models.create(body=body)

    asyncio.run(scenario())
