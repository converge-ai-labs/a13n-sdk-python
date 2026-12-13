from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.browser_binding import BrowserBinding


T = TypeVar("T", bound="BrowserBindingsUpdate")


@_attrs_define(repr=False)
class BrowserBindingsUpdate:
    """
    Attributes:
        items (list[BrowserBinding | str]):
    """

    items: list[BrowserBinding | str]

    def to_dict(self) -> dict[str, Any]:
        from ..models.browser_binding import BrowserBinding

        items = []
        for componentsschemas_browser_bindings_input_input_item_data in self.items:
            componentsschemas_browser_bindings_input_input_item: dict[str, Any] | str
            if isinstance(componentsschemas_browser_bindings_input_input_item_data, BrowserBinding):
                componentsschemas_browser_bindings_input_input_item = (
                    componentsschemas_browser_bindings_input_input_item_data.to_dict()
                )
            else:
                componentsschemas_browser_bindings_input_input_item = (
                    componentsschemas_browser_bindings_input_input_item_data
                )
            items.append(componentsschemas_browser_bindings_input_input_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser_binding import BrowserBinding

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for componentsschemas_browser_bindings_input_input_item_data in _items:

            def _parse_componentsschemas_browser_bindings_input_input_item(data: object) -> BrowserBinding | str:
                from a13n._union import choose_union

                branch = choose_union(data, "944e10f4d832")
                if branch == 0:
                    return cast(str, data)
                if branch == 1:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_browser_binding_input_input_type_1 = BrowserBinding.from_dict(data)

                    return componentsschemas_browser_binding_input_input_type_1
                raise ValueError("Value does not match its Service union branch")

            componentsschemas_browser_bindings_input_input_item = (
                _parse_componentsschemas_browser_bindings_input_input_item(
                    componentsschemas_browser_bindings_input_input_item_data
                )
            )

            items.append(componentsschemas_browser_bindings_input_input_item)

        browser_bindings_update = cls(
            items=items,
        )

        return browser_bindings_update
