from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.overlay_arrow_tone import OverlayArrowTone

T = TypeVar("T", bound="OverlayArrow")


@_attrs_define(repr=False)
class OverlayArrow:
    """
    Attributes:
        id (str):
        kind (Literal['arrow']):
        label (None | str):
        tone (OverlayArrowTone):
        x1 (int):
        x2 (int):
        y1 (int):
        y2 (int):
    """

    id: str
    kind: Literal["arrow"]
    label: str | None
    tone: OverlayArrowTone
    x1: int
    x2: int
    y1: int
    y2: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        label: str | None
        label = self.label

        tone = self.tone.value

        x1 = self.x1

        x2 = self.x2

        y1 = self.y1

        y2 = self.y2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "label": label,
                "tone": tone,
                "x1": x1,
                "x2": x2,
                "y1": y1,
                "y2": y2,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind")
        if kind != "arrow" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["arrow"], kind)

        def _parse_label(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        label = _parse_label(d.pop("label"))

        tone = OverlayArrowTone(d.pop("tone"))

        x1 = d.pop("x1")

        x2 = d.pop("x2")

        y1 = d.pop("y1")

        y2 = d.pop("y2")

        overlay_arrow = cls(
            id=id,
            kind=kind,
            label=label,
            tone=tone,
            x1=x1,
            x2=x2,
            y1=y1,
            y2=y2,
        )

        overlay_arrow.additional_properties = d
        return overlay_arrow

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
