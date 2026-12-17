from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.overlay_label_tone import OverlayLabelTone

T = TypeVar("T", bound="OverlayLabel")


@_attrs_define(repr=False)
class OverlayLabel:
    """
    Attributes:
        id (str):
        kind (Literal['label']):
        label (None | str):
        text (str):
        tone (OverlayLabelTone):
        x (int):
        y (int):
    """

    id: str
    kind: Literal["label"]
    label: str | None
    text: str
    tone: OverlayLabelTone
    x: int
    y: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        label: str | None
        label = self.label

        text = self.text

        tone = self.tone.value

        x = self.x

        y = self.y

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "label": label,
                "text": text,
                "tone": tone,
                "x": x,
                "y": y,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind")
        if kind != "label" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["label"], kind)

        def _parse_label(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        label = _parse_label(d.pop("label"))

        text = d.pop("text")

        tone = OverlayLabelTone(d.pop("tone"))

        x = d.pop("x")

        y = d.pop("y")

        overlay_label = cls(
            id=id,
            kind=kind,
            label=label,
            text=text,
            tone=tone,
            x=x,
            y=y,
        )

        overlay_label.additional_properties = d
        return overlay_label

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
