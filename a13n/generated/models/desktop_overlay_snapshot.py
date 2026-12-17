from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.overlay_arrow import OverlayArrow
    from ..models.overlay_cursor import OverlayCursor
    from ..models.overlay_label import OverlayLabel
    from ..models.overlay_point import OverlayPoint
    from ..models.overlay_shape import OverlayShape
    from ..models.overlay_target import OverlayTarget


T = TypeVar("T", bound="DesktopOverlaySnapshot")


@_attrs_define(repr=False)
class DesktopOverlaySnapshot:
    """
    Attributes:
        items (list[OverlayArrow | OverlayLabel | OverlayPoint | OverlayShape]):
        revision (int):
        target (None | OverlayTarget):
        ttl_ms (int | None):
        virtual_cursor (None | OverlayCursor):
    """

    items: list[OverlayArrow | OverlayLabel | OverlayPoint | OverlayShape]
    revision: int
    target: OverlayTarget | None
    ttl_ms: int | None
    virtual_cursor: OverlayCursor | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.overlay_cursor import OverlayCursor
        from ..models.overlay_label import OverlayLabel
        from ..models.overlay_point import OverlayPoint
        from ..models.overlay_shape import OverlayShape
        from ..models.overlay_target import OverlayTarget

        items = []
        for items_item_data in self.items:
            items_item: dict[str, Any]
            if isinstance(items_item_data, OverlayPoint):
                items_item = items_item_data.to_dict()
            elif isinstance(items_item_data, OverlayLabel):
                items_item = items_item_data.to_dict()
            elif isinstance(items_item_data, OverlayShape):
                items_item = items_item_data.to_dict()
            else:
                items_item = items_item_data.to_dict()

            items.append(items_item)

        revision = self.revision

        target: dict[str, Any] | None
        if isinstance(self.target, OverlayTarget):
            target = self.target.to_dict()
        else:
            target = self.target

        ttl_ms: int | None
        ttl_ms = self.ttl_ms

        virtual_cursor: dict[str, Any] | None
        if isinstance(self.virtual_cursor, OverlayCursor):
            virtual_cursor = self.virtual_cursor.to_dict()
        else:
            virtual_cursor = self.virtual_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "revision": revision,
                "target": target,
                "ttl_ms": ttl_ms,
                "virtual_cursor": virtual_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.overlay_arrow import OverlayArrow
        from ..models.overlay_cursor import OverlayCursor
        from ..models.overlay_label import OverlayLabel
        from ..models.overlay_point import OverlayPoint
        from ..models.overlay_shape import OverlayShape
        from ..models.overlay_target import OverlayTarget

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:

            def _parse_items_item(data: object) -> OverlayArrow | OverlayLabel | OverlayPoint | OverlayShape:
                from a13n._union import choose_union

                branch = choose_union(data, "4f2c94f727c6")
                if branch == 0:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    items_item_type_0 = OverlayPoint.from_dict(data)

                    return items_item_type_0
                if branch == 1:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    items_item_type_1 = OverlayLabel.from_dict(data)

                    return items_item_type_1
                if branch == 2:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    items_item_type_2 = OverlayShape.from_dict(data)

                    return items_item_type_2
                if branch == 3:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    items_item_type_3 = OverlayArrow.from_dict(data)

                    return items_item_type_3
                raise ValueError("Value does not match its Service union branch")

            items_item = _parse_items_item(items_item_data)

            items.append(items_item)

        revision = d.pop("revision")

        def _parse_target(data: object) -> OverlayTarget | None:
            if data is None:
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            target_type_0 = OverlayTarget.from_dict(data)

            return target_type_0

        target = _parse_target(d.pop("target"))

        def _parse_ttl_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ttl_ms = _parse_ttl_ms(d.pop("ttl_ms"))

        def _parse_virtual_cursor(data: object) -> OverlayCursor | None:
            if data is None:
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            virtual_cursor_type_0 = OverlayCursor.from_dict(data)

            return virtual_cursor_type_0

        virtual_cursor = _parse_virtual_cursor(d.pop("virtual_cursor"))

        desktop_overlay_snapshot = cls(
            items=items,
            revision=revision,
            target=target,
            ttl_ms=ttl_ms,
            virtual_cursor=virtual_cursor,
        )

        desktop_overlay_snapshot.additional_properties = d
        return desktop_overlay_snapshot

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
