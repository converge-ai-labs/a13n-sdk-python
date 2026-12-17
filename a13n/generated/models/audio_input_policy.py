from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AudioInputPolicy")


@_attrs_define(repr=False)
class AudioInputPolicy:
    """Base64-after byte budget for one audio file and all inline audio in a request.

    Attributes:
        max_audio_bytes (int | Omit): Maximum Base64-encoded bytes per audio file and in aggregate per model request.
    """

    max_audio_bytes: int | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        max_audio_bytes = self.max_audio_bytes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if max_audio_bytes is not OMIT:
            field_dict["max_audio_bytes"] = max_audio_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_audio_bytes = d.pop("max_audio_bytes", OMIT)

        audio_input_policy = cls(
            max_audio_bytes=max_audio_bytes,
        )

        return audio_input_policy
