from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="MediaProfileOverrideInput")


@_attrs_define(repr=False)
class MediaProfileOverrideInput:
    """Explicit native file-input capabilities. Null fields inherit the provider's value.

    Attributes:
        supported_audio_media_types (list[str] | None | Omit):
        supported_document_media_types (list[str] | None | Omit):
        supported_image_media_types (list[str] | None | Omit):
        supported_video_media_types (list[str] | None | Omit):
        supports_audio_file_input (bool | None | Omit):
        supports_document_input (bool | None | Omit):
        supports_image_input (bool | None | Omit):
        supports_video_input (bool | None | Omit):
    """

    supported_audio_media_types: list[str] | Omit | None = OMIT
    supported_document_media_types: list[str] | Omit | None = OMIT
    supported_image_media_types: list[str] | Omit | None = OMIT
    supported_video_media_types: list[str] | Omit | None = OMIT
    supports_audio_file_input: bool | Omit | None = OMIT
    supports_document_input: bool | Omit | None = OMIT
    supports_image_input: bool | Omit | None = OMIT
    supports_video_input: bool | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        supported_audio_media_types: list[str] | Omit | None
        if isinstance(self.supported_audio_media_types, Omit):
            supported_audio_media_types = OMIT
        elif isinstance(self.supported_audio_media_types, list):
            supported_audio_media_types = self.supported_audio_media_types

        else:
            supported_audio_media_types = self.supported_audio_media_types

        supported_document_media_types: list[str] | Omit | None
        if isinstance(self.supported_document_media_types, Omit):
            supported_document_media_types = OMIT
        elif isinstance(self.supported_document_media_types, list):
            supported_document_media_types = self.supported_document_media_types

        else:
            supported_document_media_types = self.supported_document_media_types

        supported_image_media_types: list[str] | Omit | None
        if isinstance(self.supported_image_media_types, Omit):
            supported_image_media_types = OMIT
        elif isinstance(self.supported_image_media_types, list):
            supported_image_media_types = self.supported_image_media_types

        else:
            supported_image_media_types = self.supported_image_media_types

        supported_video_media_types: list[str] | Omit | None
        if isinstance(self.supported_video_media_types, Omit):
            supported_video_media_types = OMIT
        elif isinstance(self.supported_video_media_types, list):
            supported_video_media_types = self.supported_video_media_types

        else:
            supported_video_media_types = self.supported_video_media_types

        supports_audio_file_input: bool | Omit | None
        if isinstance(self.supports_audio_file_input, Omit):
            supports_audio_file_input = OMIT
        else:
            supports_audio_file_input = self.supports_audio_file_input

        supports_document_input: bool | Omit | None
        if isinstance(self.supports_document_input, Omit):
            supports_document_input = OMIT
        else:
            supports_document_input = self.supports_document_input

        supports_image_input: bool | Omit | None
        if isinstance(self.supports_image_input, Omit):
            supports_image_input = OMIT
        else:
            supports_image_input = self.supports_image_input

        supports_video_input: bool | Omit | None
        if isinstance(self.supports_video_input, Omit):
            supports_video_input = OMIT
        else:
            supports_video_input = self.supports_video_input

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if supported_audio_media_types is not OMIT:
            field_dict["supported_audio_media_types"] = supported_audio_media_types
        if supported_document_media_types is not OMIT:
            field_dict["supported_document_media_types"] = supported_document_media_types
        if supported_image_media_types is not OMIT:
            field_dict["supported_image_media_types"] = supported_image_media_types
        if supported_video_media_types is not OMIT:
            field_dict["supported_video_media_types"] = supported_video_media_types
        if supports_audio_file_input is not OMIT:
            field_dict["supports_audio_file_input"] = supports_audio_file_input
        if supports_document_input is not OMIT:
            field_dict["supports_document_input"] = supports_document_input
        if supports_image_input is not OMIT:
            field_dict["supports_image_input"] = supports_image_input
        if supports_video_input is not OMIT:
            field_dict["supports_video_input"] = supports_video_input

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_supported_audio_media_types(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_audio_media_types_type_0 = cast(list[str], data)

                return supported_audio_media_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        supported_audio_media_types = _parse_supported_audio_media_types(d.pop("supported_audio_media_types", OMIT))

        def _parse_supported_document_media_types(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_document_media_types_type_0 = cast(list[str], data)

                return supported_document_media_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        supported_document_media_types = _parse_supported_document_media_types(
            d.pop("supported_document_media_types", OMIT)
        )

        def _parse_supported_image_media_types(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_image_media_types_type_0 = cast(list[str], data)

                return supported_image_media_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        supported_image_media_types = _parse_supported_image_media_types(d.pop("supported_image_media_types", OMIT))

        def _parse_supported_video_media_types(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_video_media_types_type_0 = cast(list[str], data)

                return supported_video_media_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | Omit | None, data)

        supported_video_media_types = _parse_supported_video_media_types(d.pop("supported_video_media_types", OMIT))

        def _parse_supports_audio_file_input(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        supports_audio_file_input = _parse_supports_audio_file_input(d.pop("supports_audio_file_input", OMIT))

        def _parse_supports_document_input(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        supports_document_input = _parse_supports_document_input(d.pop("supports_document_input", OMIT))

        def _parse_supports_image_input(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        supports_image_input = _parse_supports_image_input(d.pop("supports_image_input", OMIT))

        def _parse_supports_video_input(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        supports_video_input = _parse_supports_video_input(d.pop("supports_video_input", OMIT))

        media_profile_override_input = cls(
            supported_audio_media_types=supported_audio_media_types,
            supported_document_media_types=supported_document_media_types,
            supported_image_media_types=supported_image_media_types,
            supported_video_media_types=supported_video_media_types,
            supports_audio_file_input=supports_audio_file_input,
            supports_document_input=supports_document_input,
            supports_image_input=supports_image_input,
            supports_video_input=supports_video_input,
        )

        return media_profile_override_input
