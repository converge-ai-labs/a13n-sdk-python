from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="UrlInputSupportInput")


@_attrs_define(repr=False)
class UrlInputSupportInput:
    """URL subtypes consumed natively by the selected transport.

    Attributes:
        video (list[Literal['youtube']] | Omit):
    """

    video: list[Literal["youtube"]] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        video: list[Literal["youtube"]] | Omit = OMIT
        if not isinstance(self.video, Omit):
            video = self.video

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if video is not OMIT:
            field_dict["video"] = video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _video = d.pop("video", OMIT)
        video: list[Literal["youtube"]] | Omit = OMIT
        if _video is not OMIT:
            video = []
            for video_item_data in _video:
                video_item = video_item_data
                if video_item != "youtube" or type(video_item) is not str:
                    raise ValueError("video_item does not match its Service const")
                video_item = cast(Literal["youtube"], video_item)
                video.append(video_item)

        url_input_support_input = cls(
            video=video,
        )

        return url_input_support_input
