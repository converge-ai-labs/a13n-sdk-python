from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.browser_resize_result_status import BrowserResizeResultStatus
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.browser_size import BrowserSize


T = TypeVar("T", bound="BrowserResizeResult")


@_attrs_define(repr=False)
class BrowserResizeResult:
    """
    Attributes:
        requested (BrowserSize):
        status (BrowserResizeResultStatus):
        actual (BrowserSize | None | Omit):
        display (BrowserSize | None | Omit):
        reobserve (bool | Omit):
    """

    requested: BrowserSize
    status: BrowserResizeResultStatus
    actual: BrowserSize | Omit | None = OMIT
    display: BrowserSize | Omit | None = OMIT
    reobserve: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.browser_size import BrowserSize

        requested = self.requested.to_dict()

        status = self.status.value

        actual: dict[str, Any] | Omit | None
        if isinstance(self.actual, Omit):
            actual = OMIT
        elif isinstance(self.actual, BrowserSize):
            actual = self.actual.to_dict()
        else:
            actual = self.actual

        display: dict[str, Any] | Omit | None
        if isinstance(self.display, Omit):
            display = OMIT
        elif isinstance(self.display, BrowserSize):
            display = self.display.to_dict()
        else:
            display = self.display

        reobserve = self.reobserve

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requested": requested,
                "status": status,
            }
        )
        if actual is not OMIT:
            field_dict["actual"] = actual
        if display is not OMIT:
            field_dict["display"] = display
        if reobserve is not OMIT:
            field_dict["reobserve"] = reobserve

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser_size import BrowserSize

        d = dict(src_dict)
        requested = BrowserSize.from_dict(d.pop("requested"))

        status = BrowserResizeResultStatus(d.pop("status"))

        def _parse_actual(data: object) -> BrowserSize | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                actual_type_0 = BrowserSize.from_dict(data)

                return actual_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BrowserSize | Omit | None, data)

        actual = _parse_actual(d.pop("actual", OMIT))

        def _parse_display(data: object) -> BrowserSize | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                display_type_0 = BrowserSize.from_dict(data)

                return display_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BrowserSize | Omit | None, data)

        display = _parse_display(d.pop("display", OMIT))

        reobserve = d.pop("reobserve", OMIT)

        browser_resize_result = cls(
            requested=requested,
            status=status,
            actual=actual,
            display=display,
            reobserve=reobserve,
        )

        return browser_resize_result
