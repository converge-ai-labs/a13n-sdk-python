from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.audio_input_policy import AudioInputPolicy
    from ..models.image_input_policy import ImageInputPolicy
    from ..models.media_profile_override_output import MediaProfileOverrideOutput
    from ..models.url_input_support_output import UrlInputSupportOutput
    from ..models.video_input_policy import VideoInputPolicy


T = TypeVar("T", bound="HarnessModelCharacteristicsOutput")


@_attrs_define(repr=False)
class HarnessModelCharacteristicsOutput:
    """Resolved Harness characteristics of the active Agent model.

    Attributes:
        audio_input (AudioInputPolicy | Omit): Base64-after byte budget for one audio file and all inline audio in a
            request.
        capabilities (list[str] | Omit):
        compact_threshold (float | Omit):
        context_window_tokens (int | None | Omit):
        image_input (ImageInputPolicy | None | Omit): Image preparation policy; omitted uses native defaults, null
            disables automatic preparation.
        media_profile (MediaProfileOverrideOutput | None | Omit): Native file-input profile overrides for the model;
            null fields inherit provider defaults.
        proactive_context_management_threshold (float | None | Omit):
        url_input (UrlInputSupportOutput | Omit): URL subtypes consumed natively by the selected transport.
        video_input (VideoInputPolicy | Omit): Base64-after byte budget for both one video and all inline videos in a
            request.
    """

    audio_input: AudioInputPolicy | Omit = OMIT
    capabilities: list[str] | Omit = OMIT
    compact_threshold: float | Omit = OMIT
    context_window_tokens: int | Omit | None = OMIT
    image_input: ImageInputPolicy | Omit | None = OMIT
    media_profile: MediaProfileOverrideOutput | Omit | None = OMIT
    proactive_context_management_threshold: float | Omit | None = OMIT
    url_input: UrlInputSupportOutput | Omit = OMIT
    video_input: VideoInputPolicy | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.image_input_policy import ImageInputPolicy
        from ..models.media_profile_override_output import MediaProfileOverrideOutput

        audio_input: dict[str, Any] | Omit = OMIT
        if not isinstance(self.audio_input, Omit):
            audio_input = self.audio_input.to_dict()

        capabilities: list[str] | Omit = OMIT
        if not isinstance(self.capabilities, Omit):
            capabilities = self.capabilities

        compact_threshold = self.compact_threshold

        context_window_tokens: int | Omit | None
        if isinstance(self.context_window_tokens, Omit):
            context_window_tokens = OMIT
        else:
            context_window_tokens = self.context_window_tokens

        image_input: dict[str, Any] | Omit | None
        if isinstance(self.image_input, Omit):
            image_input = OMIT
        elif isinstance(self.image_input, ImageInputPolicy):
            image_input = self.image_input.to_dict()
        else:
            image_input = self.image_input

        media_profile: dict[str, Any] | Omit | None
        if isinstance(self.media_profile, Omit):
            media_profile = OMIT
        elif isinstance(self.media_profile, MediaProfileOverrideOutput):
            media_profile = self.media_profile.to_dict()
        else:
            media_profile = self.media_profile

        proactive_context_management_threshold: float | Omit | None
        if isinstance(self.proactive_context_management_threshold, Omit):
            proactive_context_management_threshold = OMIT
        else:
            proactive_context_management_threshold = self.proactive_context_management_threshold

        url_input: dict[str, Any] | Omit = OMIT
        if not isinstance(self.url_input, Omit):
            url_input = self.url_input.to_dict()

        video_input: dict[str, Any] | Omit = OMIT
        if not isinstance(self.video_input, Omit):
            video_input = self.video_input.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if audio_input is not OMIT:
            field_dict["audio_input"] = audio_input
        if capabilities is not OMIT:
            field_dict["capabilities"] = capabilities
        if compact_threshold is not OMIT:
            field_dict["compact_threshold"] = compact_threshold
        if context_window_tokens is not OMIT:
            field_dict["context_window_tokens"] = context_window_tokens
        if image_input is not OMIT:
            field_dict["image_input"] = image_input
        if media_profile is not OMIT:
            field_dict["media_profile"] = media_profile
        if proactive_context_management_threshold is not OMIT:
            field_dict["proactive_context_management_threshold"] = proactive_context_management_threshold
        if url_input is not OMIT:
            field_dict["url_input"] = url_input
        if video_input is not OMIT:
            field_dict["video_input"] = video_input

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audio_input_policy import AudioInputPolicy
        from ..models.image_input_policy import ImageInputPolicy
        from ..models.media_profile_override_output import MediaProfileOverrideOutput
        from ..models.url_input_support_output import UrlInputSupportOutput
        from ..models.video_input_policy import VideoInputPolicy

        d = dict(src_dict)
        _audio_input = d.pop("audio_input", OMIT)
        audio_input: AudioInputPolicy | Omit
        if isinstance(_audio_input, Omit):
            audio_input = OMIT
        else:
            audio_input = AudioInputPolicy.from_dict(_audio_input)

        capabilities = cast(list[str], d.pop("capabilities", OMIT))

        compact_threshold = d.pop("compact_threshold", OMIT)

        def _parse_context_window_tokens(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        context_window_tokens = _parse_context_window_tokens(d.pop("context_window_tokens", OMIT))

        def _parse_image_input(data: object) -> ImageInputPolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            image_input_type_0 = ImageInputPolicy.from_dict(data)

            return image_input_type_0

        image_input = _parse_image_input(d.pop("image_input", OMIT))

        def _parse_media_profile(data: object) -> MediaProfileOverrideOutput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            media_profile_type_0 = MediaProfileOverrideOutput.from_dict(data)

            return media_profile_type_0

        media_profile = _parse_media_profile(d.pop("media_profile", OMIT))

        def _parse_proactive_context_management_threshold(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        proactive_context_management_threshold = _parse_proactive_context_management_threshold(
            d.pop("proactive_context_management_threshold", OMIT)
        )

        _url_input = d.pop("url_input", OMIT)
        url_input: UrlInputSupportOutput | Omit
        if isinstance(_url_input, Omit):
            url_input = OMIT
        else:
            url_input = UrlInputSupportOutput.from_dict(_url_input)

        _video_input = d.pop("video_input", OMIT)
        video_input: VideoInputPolicy | Omit
        if isinstance(_video_input, Omit):
            video_input = OMIT
        else:
            video_input = VideoInputPolicy.from_dict(_video_input)

        harness_model_characteristics_output = cls(
            audio_input=audio_input,
            capabilities=capabilities,
            compact_threshold=compact_threshold,
            context_window_tokens=context_window_tokens,
            image_input=image_input,
            media_profile=media_profile,
            proactive_context_management_threshold=proactive_context_management_threshold,
            url_input=url_input,
            video_input=video_input,
        )

        return harness_model_characteristics_output
