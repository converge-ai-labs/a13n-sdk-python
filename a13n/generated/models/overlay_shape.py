from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.overlay_shape_kind import OverlayShapeKind
from ..models.overlay_shape_tone import OverlayShapeTone

T = TypeVar("T", bound="OverlayShape")


@_attrs_define(repr=False)
class OverlayShape:
    """
    Attributes:
        height (int):
        id (str):
        kind (OverlayShapeKind):
        label (None | str):
        tone (OverlayShapeTone):
        width (int):
        x (int):
        y (int):
    """

    height: int
    id: str
    kind: OverlayShapeKind
    label: str | None
    tone: OverlayShapeTone
    width: int
    x: int
    y: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        id = self.id

        kind = self.kind.value

        label: str | None
        label = self.label

        tone = self.tone.value

        width = self.width

        x = self.x

        y = self.y

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "id": id,
                "kind": kind,
                "label": label,
                "tone": tone,
                "width": width,
                "x": x,
                "y": y,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        height = d.pop("height")

        id = d.pop("id")

        kind = OverlayShapeKind(d.pop("kind"))

        def _parse_label(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        label = _parse_label(d.pop("label"))

        tone = OverlayShapeTone(d.pop("tone"))

        width = d.pop("width")

        x = d.pop("x")

        y = d.pop("y")

        overlay_shape = cls(
            height=height,
            id=id,
            kind=kind,
            label=label,
            tone=tone,
            width=width,
            x=x,
            y=y,
        )

        overlay_shape.additional_properties = d
        return overlay_shape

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
