from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transport import Transport
from ..types import OMIT, Omit

T = TypeVar("T", bound="RealtimeAvailability")


@_attrs_define(repr=False)
class RealtimeAvailability:
    """
    Attributes:
        accepts_images (bool | Omit):
        accepts_text (bool | Omit):
        audio_input_hz (int | None | Omit):
        audio_output_hz (int | None | Omit):
        can_start (bool | Omit):
        maturity (Literal['alpha'] | Omit):
        max_duration_seconds (int | None | Omit):
        max_images_per_input (int | Omit):
        realtime (bool | Omit):
        reason (None | str | Omit):
        supported_image_types (list[str] | Omit):
        supports_interruption (bool | Omit):
        transports (list[Transport] | Omit):
    """

    accepts_images: bool | Omit = OMIT
    accepts_text: bool | Omit = OMIT
    audio_input_hz: int | Omit | None = OMIT
    audio_output_hz: int | Omit | None = OMIT
    can_start: bool | Omit = OMIT
    maturity: Literal["alpha"] | Omit = OMIT
    max_duration_seconds: int | Omit | None = OMIT
    max_images_per_input: int | Omit = OMIT
    realtime: bool | Omit = OMIT
    reason: str | Omit | None = OMIT
    supported_image_types: list[str] | Omit = OMIT
    supports_interruption: bool | Omit = OMIT
    transports: list[Transport] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepts_images = self.accepts_images

        accepts_text = self.accepts_text

        audio_input_hz: int | Omit | None
        if isinstance(self.audio_input_hz, Omit):
            audio_input_hz = OMIT
        else:
            audio_input_hz = self.audio_input_hz

        audio_output_hz: int | Omit | None
        if isinstance(self.audio_output_hz, Omit):
            audio_output_hz = OMIT
        else:
            audio_output_hz = self.audio_output_hz

        can_start = self.can_start

        maturity = self.maturity

        max_duration_seconds: int | Omit | None
        if isinstance(self.max_duration_seconds, Omit):
            max_duration_seconds = OMIT
        else:
            max_duration_seconds = self.max_duration_seconds

        max_images_per_input = self.max_images_per_input

        realtime = self.realtime

        reason: str | Omit | None
        if isinstance(self.reason, Omit):
            reason = OMIT
        else:
            reason = self.reason

        supported_image_types: list[str] | Omit = OMIT
        if not isinstance(self.supported_image_types, Omit):
            supported_image_types = self.supported_image_types

        supports_interruption = self.supports_interruption

        transports: list[str] | Omit = OMIT
        if not isinstance(self.transports, Omit):
            transports = []
            for transports_item_data in self.transports:
                transports_item = transports_item_data.value
                transports.append(transports_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepts_images is not OMIT:
            field_dict["accepts_images"] = accepts_images
        if accepts_text is not OMIT:
            field_dict["accepts_text"] = accepts_text
        if audio_input_hz is not OMIT:
            field_dict["audio_input_hz"] = audio_input_hz
        if audio_output_hz is not OMIT:
            field_dict["audio_output_hz"] = audio_output_hz
        if can_start is not OMIT:
            field_dict["can_start"] = can_start
        if maturity is not OMIT:
            field_dict["maturity"] = maturity
        if max_duration_seconds is not OMIT:
            field_dict["max_duration_seconds"] = max_duration_seconds
        if max_images_per_input is not OMIT:
            field_dict["max_images_per_input"] = max_images_per_input
        if realtime is not OMIT:
            field_dict["realtime"] = realtime
        if reason is not OMIT:
            field_dict["reason"] = reason
        if supported_image_types is not OMIT:
            field_dict["supported_image_types"] = supported_image_types
        if supports_interruption is not OMIT:
            field_dict["supports_interruption"] = supports_interruption
        if transports is not OMIT:
            field_dict["transports"] = transports

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepts_images = d.pop("accepts_images", OMIT)

        accepts_text = d.pop("accepts_text", OMIT)

        def _parse_audio_input_hz(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        audio_input_hz = _parse_audio_input_hz(d.pop("audio_input_hz", OMIT))

        def _parse_audio_output_hz(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        audio_output_hz = _parse_audio_output_hz(d.pop("audio_output_hz", OMIT))

        can_start = d.pop("can_start", OMIT)

        maturity = d.pop("maturity", OMIT)
        if not isinstance(maturity, Omit) and (maturity != "alpha" or type(maturity) is not str):
            raise ValueError("maturity does not match its Service const")
        maturity = cast(Literal["alpha"] | Omit, maturity)

        def _parse_max_duration_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        max_duration_seconds = _parse_max_duration_seconds(d.pop("max_duration_seconds", OMIT))

        max_images_per_input = d.pop("max_images_per_input", OMIT)

        realtime = d.pop("realtime", OMIT)

        def _parse_reason(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        reason = _parse_reason(d.pop("reason", OMIT))

        supported_image_types = cast(list[str], d.pop("supported_image_types", OMIT))

        supports_interruption = d.pop("supports_interruption", OMIT)

        _transports = d.pop("transports", OMIT)
        transports: list[Transport] | Omit = OMIT
        if _transports is not OMIT:
            transports = []
            for transports_item_data in _transports:
                transports_item = Transport(transports_item_data)

                transports.append(transports_item)

        realtime_availability = cls(
            accepts_images=accepts_images,
            accepts_text=accepts_text,
            audio_input_hz=audio_input_hz,
            audio_output_hz=audio_output_hz,
            can_start=can_start,
            maturity=maturity,
            max_duration_seconds=max_duration_seconds,
            max_images_per_input=max_images_per_input,
            realtime=realtime,
            reason=reason,
            supported_image_types=supported_image_types,
            supports_interruption=supports_interruption,
            transports=transports,
        )

        realtime_availability.additional_properties = d
        return realtime_availability

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
