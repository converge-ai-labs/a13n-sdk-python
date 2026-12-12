from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="MediaDefaults")


@_attrs_define(repr=False)
class MediaDefaults:
    """A workspace's media-understanding models for agents that select none for a kind; `id` is the workspace's.

    Attributes:
        id (str):
        version (int):
        audio (None | str | Omit):
        document (None | str | Omit):
        image (None | str | Omit):
        video (None | str | Omit):
    """

    id: str
    version: int
    audio: str | Omit | None = OMIT
    document: str | Omit | None = OMIT
    image: str | Omit | None = OMIT
    video: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        version = self.version

        audio: str | Omit | None
        if isinstance(self.audio, Omit):
            audio = OMIT
        else:
            audio = self.audio

        document: str | Omit | None
        if isinstance(self.document, Omit):
            document = OMIT
        else:
            document = self.document

        image: str | Omit | None
        if isinstance(self.image, Omit):
            image = OMIT
        else:
            image = self.image

        video: str | Omit | None
        if isinstance(self.video, Omit):
            video = OMIT
        else:
            video = self.video

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "version": version,
            }
        )
        if audio is not OMIT:
            field_dict["audio"] = audio
        if document is not OMIT:
            field_dict["document"] = document
        if image is not OMIT:
            field_dict["image"] = image
        if video is not OMIT:
            field_dict["video"] = video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        version = d.pop("version")

        def _parse_audio(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        audio = _parse_audio(d.pop("audio", OMIT))

        def _parse_document(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        document = _parse_document(d.pop("document", OMIT))

        def _parse_image(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        image = _parse_image(d.pop("image", OMIT))

        def _parse_video(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        video = _parse_video(d.pop("video", OMIT))

        media_defaults = cls(
            id=id,
            version=version,
            audio=audio,
            document=document,
            image=image,
            video=video,
        )

        return media_defaults

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
