from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transport import Transport
from ..types import UNSET, Unset

T = TypeVar("T", bound="RealtimeAvailability")


@_attrs_define(repr=False)
class RealtimeAvailability:
    """
    Attributes:
        accepts_images (bool | Unset):
        accepts_text (bool | Unset):
        audio_input_hz (int | None | Unset):
        audio_output_hz (int | None | Unset):
        can_start (bool | Unset):
        maturity (Literal['alpha'] | Unset):
        max_duration_seconds (int | None | Unset):
        max_images_per_input (int | Unset):
        realtime (bool | Unset):
        reason (None | str | Unset):
        supported_image_types (list[str] | Unset):
        supports_interruption (bool | Unset):
        transports (list[Transport] | Unset):
    """

    accepts_images: bool | Unset = UNSET
    accepts_text: bool | Unset = UNSET
    audio_input_hz: int | Unset | None = UNSET
    audio_output_hz: int | Unset | None = UNSET
    can_start: bool | Unset = UNSET
    maturity: Literal["alpha"] | Unset = UNSET
    max_duration_seconds: int | Unset | None = UNSET
    max_images_per_input: int | Unset = UNSET
    realtime: bool | Unset = UNSET
    reason: str | Unset | None = UNSET
    supported_image_types: list[str] | Unset = UNSET
    supports_interruption: bool | Unset = UNSET
    transports: list[Transport] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepts_images = self.accepts_images

        accepts_text = self.accepts_text

        audio_input_hz: int | Unset | None
        if isinstance(self.audio_input_hz, Unset):
            audio_input_hz = UNSET
        else:
            audio_input_hz = self.audio_input_hz

        audio_output_hz: int | Unset | None
        if isinstance(self.audio_output_hz, Unset):
            audio_output_hz = UNSET
        else:
            audio_output_hz = self.audio_output_hz

        can_start = self.can_start

        maturity = self.maturity

        max_duration_seconds: int | Unset | None
        if isinstance(self.max_duration_seconds, Unset):
            max_duration_seconds = UNSET
        else:
            max_duration_seconds = self.max_duration_seconds

        max_images_per_input = self.max_images_per_input

        realtime = self.realtime

        reason: str | Unset | None
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        supported_image_types: list[str] | Unset = UNSET
        if not isinstance(self.supported_image_types, Unset):
            supported_image_types = self.supported_image_types

        supports_interruption = self.supports_interruption

        transports: list[str] | Unset = UNSET
        if not isinstance(self.transports, Unset):
            transports = []
            for transports_item_data in self.transports:
                transports_item = transports_item_data.value
                transports.append(transports_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepts_images is not UNSET:
            field_dict["accepts_images"] = accepts_images
        if accepts_text is not UNSET:
            field_dict["accepts_text"] = accepts_text
        if audio_input_hz is not UNSET:
            field_dict["audio_input_hz"] = audio_input_hz
        if audio_output_hz is not UNSET:
            field_dict["audio_output_hz"] = audio_output_hz
        if can_start is not UNSET:
            field_dict["can_start"] = can_start
        if maturity is not UNSET:
            field_dict["maturity"] = maturity
        if max_duration_seconds is not UNSET:
            field_dict["max_duration_seconds"] = max_duration_seconds
        if max_images_per_input is not UNSET:
            field_dict["max_images_per_input"] = max_images_per_input
        if realtime is not UNSET:
            field_dict["realtime"] = realtime
        if reason is not UNSET:
            field_dict["reason"] = reason
        if supported_image_types is not UNSET:
            field_dict["supported_image_types"] = supported_image_types
        if supports_interruption is not UNSET:
            field_dict["supports_interruption"] = supports_interruption
        if transports is not UNSET:
            field_dict["transports"] = transports

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepts_images = d.pop("accepts_images", UNSET)

        accepts_text = d.pop("accepts_text", UNSET)

        def _parse_audio_input_hz(data: object) -> int | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | Unset | None, data)

        audio_input_hz = _parse_audio_input_hz(d.pop("audio_input_hz", UNSET))

        def _parse_audio_output_hz(data: object) -> int | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | Unset | None, data)

        audio_output_hz = _parse_audio_output_hz(d.pop("audio_output_hz", UNSET))

        can_start = d.pop("can_start", UNSET)

        maturity = cast(Literal["alpha"] | Unset, d.pop("maturity", UNSET))
        if maturity != "alpha" and not isinstance(maturity, Unset):
            raise ValueError(f"maturity must match const 'alpha', got '{maturity}'")

        def _parse_max_duration_seconds(data: object) -> int | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | Unset | None, data)

        max_duration_seconds = _parse_max_duration_seconds(d.pop("max_duration_seconds", UNSET))

        max_images_per_input = d.pop("max_images_per_input", UNSET)

        realtime = d.pop("realtime", UNSET)

        def _parse_reason(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        supported_image_types = cast(list[str], d.pop("supported_image_types", UNSET))

        supports_interruption = d.pop("supports_interruption", UNSET)

        _transports = d.pop("transports", UNSET)
        transports: list[Transport] | Unset = UNSET
        if _transports is not UNSET:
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
