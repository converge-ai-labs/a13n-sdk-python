from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.harness_model_characteristics_output import HarnessModelCharacteristicsOutput
    from ..models.model_config_output_extra_body import ModelConfigOutputExtraBody
    from ..models.model_config_output_extra_headers import ModelConfigOutputExtraHeaders
    from ..models.model_config_output_settings import ModelConfigOutputSettings


T = TypeVar("T", bound="ModelConfigOutput")


@_attrs_define(repr=False)
class ModelConfigOutput:
    """
    Attributes:
        model_api (str):
        model_name (str):
        characteristics (HarnessModelCharacteristicsOutput | Omit): Resolved Harness characteristics of the active
            Agent model.
        extra_body (ModelConfigOutputExtraBody | Omit):
        extra_headers (ModelConfigOutputExtraHeaders | Omit):
        max_tokens (int | None | Omit):
        settings (ModelConfigOutputSettings | Omit):
        temperature (float | None | Omit):
        top_p (float | None | Omit):
    """

    model_api: str
    model_name: str
    characteristics: HarnessModelCharacteristicsOutput | Omit = OMIT
    extra_body: ModelConfigOutputExtraBody | Omit = OMIT
    extra_headers: ModelConfigOutputExtraHeaders | Omit = OMIT
    max_tokens: int | Omit | None = OMIT
    settings: ModelConfigOutputSettings | Omit = OMIT
    temperature: float | Omit | None = OMIT
    top_p: float | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        model_api = self.model_api

        model_name = self.model_name

        characteristics: dict[str, Any] | Omit = OMIT
        if not isinstance(self.characteristics, Omit):
            characteristics = self.characteristics.to_dict()

        extra_body: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extra_body, Omit):
            extra_body = self.extra_body.to_dict()

        extra_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extra_headers, Omit):
            extra_headers = self.extra_headers.to_dict()

        max_tokens: int | Omit | None
        if isinstance(self.max_tokens, Omit):
            max_tokens = OMIT
        else:
            max_tokens = self.max_tokens

        settings: dict[str, Any] | Omit = OMIT
        if not isinstance(self.settings, Omit):
            settings = self.settings.to_dict()

        temperature: float | Omit | None
        if isinstance(self.temperature, Omit):
            temperature = OMIT
        else:
            temperature = self.temperature

        top_p: float | Omit | None
        if isinstance(self.top_p, Omit):
            top_p = OMIT
        else:
            top_p = self.top_p

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model_api": model_api,
                "model_name": model_name,
            }
        )
        if characteristics is not OMIT:
            field_dict["characteristics"] = characteristics
        if extra_body is not OMIT:
            field_dict["extra_body"] = extra_body
        if extra_headers is not OMIT:
            field_dict["extra_headers"] = extra_headers
        if max_tokens is not OMIT:
            field_dict["max_tokens"] = max_tokens
        if settings is not OMIT:
            field_dict["settings"] = settings
        if temperature is not OMIT:
            field_dict["temperature"] = temperature
        if top_p is not OMIT:
            field_dict["top_p"] = top_p

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.harness_model_characteristics_output import HarnessModelCharacteristicsOutput
        from ..models.model_config_output_extra_body import ModelConfigOutputExtraBody
        from ..models.model_config_output_extra_headers import ModelConfigOutputExtraHeaders
        from ..models.model_config_output_settings import ModelConfigOutputSettings

        d = dict(src_dict)
        model_api = d.pop("model_api")

        model_name = d.pop("model_name")

        _characteristics = d.pop("characteristics", OMIT)
        characteristics: HarnessModelCharacteristicsOutput | Omit
        if isinstance(_characteristics, Omit):
            characteristics = OMIT
        else:
            characteristics = HarnessModelCharacteristicsOutput.from_dict(_characteristics)

        _extra_body = d.pop("extra_body", OMIT)
        extra_body: ModelConfigOutputExtraBody | Omit
        if isinstance(_extra_body, Omit):
            extra_body = OMIT
        else:
            extra_body = ModelConfigOutputExtraBody.from_dict(_extra_body)

        _extra_headers = d.pop("extra_headers", OMIT)
        extra_headers: ModelConfigOutputExtraHeaders | Omit
        if isinstance(_extra_headers, Omit):
            extra_headers = OMIT
        else:
            extra_headers = ModelConfigOutputExtraHeaders.from_dict(_extra_headers)

        def _parse_max_tokens(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        max_tokens = _parse_max_tokens(d.pop("max_tokens", OMIT))

        _settings = d.pop("settings", OMIT)
        settings: ModelConfigOutputSettings | Omit
        if isinstance(_settings, Omit):
            settings = OMIT
        else:
            settings = ModelConfigOutputSettings.from_dict(_settings)

        def _parse_temperature(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        temperature = _parse_temperature(d.pop("temperature", OMIT))

        def _parse_top_p(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        top_p = _parse_top_p(d.pop("top_p", OMIT))

        model_config_output = cls(
            model_api=model_api,
            model_name=model_name,
            characteristics=characteristics,
            extra_body=extra_body,
            extra_headers=extra_headers,
            max_tokens=max_tokens,
            settings=settings,
            temperature=temperature,
            top_p=top_p,
        )

        return model_config_output
