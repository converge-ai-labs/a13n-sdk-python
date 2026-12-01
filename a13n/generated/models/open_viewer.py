from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.open_viewer_mode import OpenViewerMode
from ..types import OMIT, Omit

T = TypeVar("T", bound="OpenViewer")


@_attrs_define(repr=False)
class OpenViewer:
    """
    Attributes:
        episode (int | None | Omit):
        generation (int | None | Omit):
        mode (OpenViewerMode | Omit):
        viewer_id (None | str | Omit):
    """

    episode: int | Omit | None = OMIT
    generation: int | Omit | None = OMIT
    mode: OpenViewerMode | Omit = OMIT
    viewer_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        episode: int | Omit | None
        if isinstance(self.episode, Omit):
            episode = OMIT
        else:
            episode = self.episode

        generation: int | Omit | None
        if isinstance(self.generation, Omit):
            generation = OMIT
        else:
            generation = self.generation

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        viewer_id: str | Omit | None
        if isinstance(self.viewer_id, Omit):
            viewer_id = OMIT
        else:
            viewer_id = self.viewer_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if episode is not OMIT:
            field_dict["episode"] = episode
        if generation is not OMIT:
            field_dict["generation"] = generation
        if mode is not OMIT:
            field_dict["mode"] = mode
        if viewer_id is not OMIT:
            field_dict["viewer_id"] = viewer_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_episode(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        episode = _parse_episode(d.pop("episode", OMIT))

        def _parse_generation(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        generation = _parse_generation(d.pop("generation", OMIT))

        _mode = d.pop("mode", OMIT)
        mode: OpenViewerMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = OpenViewerMode(_mode)

        def _parse_viewer_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        viewer_id = _parse_viewer_id(d.pop("viewer_id", OMIT))

        open_viewer = cls(
            episode=episode,
            generation=generation,
            mode=mode,
            viewer_id=viewer_id,
        )

        return open_viewer
