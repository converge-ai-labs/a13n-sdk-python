from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.geometry_change_mode import GeometryChangeMode

if TYPE_CHECKING:
    from ..models.display_size import DisplaySize
    from ..models.viewport_size import ViewportSize


T = TypeVar("T", bound="GeometryChange")


@_attrs_define(repr=False)
class GeometryChange:
    """
    Attributes:
        episode (int):
        generation (int):
        mode (GeometryChangeMode):
        size (DisplaySize | ViewportSize):
    """

    episode: int
    generation: int
    mode: GeometryChangeMode
    size: DisplaySize | ViewportSize

    def to_dict(self) -> dict[str, Any]:
        from ..models.display_size import DisplaySize

        episode = self.episode

        generation = self.generation

        mode = self.mode.value

        size: dict[str, Any]
        if isinstance(self.size, DisplaySize):
            size = self.size.to_dict()
        else:
            size = self.size.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "episode": episode,
                "generation": generation,
                "mode": mode,
                "size": size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.display_size import DisplaySize
        from ..models.viewport_size import ViewportSize

        d = dict(src_dict)
        episode = d.pop("episode")

        generation = d.pop("generation")

        mode = GeometryChangeMode(d.pop("mode"))

        def _parse_size(data: object) -> DisplaySize | ViewportSize:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                size_type_0 = DisplaySize.from_dict(data)

                return size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            size_type_1 = ViewportSize.from_dict(data)

            return size_type_1

        size = _parse_size(d.pop("size"))

        geometry_change = cls(
            episode=episode,
            generation=generation,
            mode=mode,
            size=size,
        )

        return geometry_change
