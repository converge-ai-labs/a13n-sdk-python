from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.browser import Browser
    from ..models.browser_resize_result import BrowserResizeResult


T = TypeVar("T", bound="GeometryResult")


@_attrs_define(repr=False)
class GeometryResult:
    """
    Attributes:
        browser (Browser):
        result (BrowserResizeResult):
    """

    browser: Browser
    result: BrowserResizeResult
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        browser = self.browser.to_dict()

        result = self.result.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "browser": browser,
                "result": result,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser import Browser
        from ..models.browser_resize_result import BrowserResizeResult

        d = dict(src_dict)
        browser = Browser.from_dict(d.pop("browser"))

        result = BrowserResizeResult.from_dict(d.pop("result"))

        geometry_result = cls(
            browser=browser,
            result=result,
        )

        geometry_result.additional_properties = d
        return geometry_result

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
