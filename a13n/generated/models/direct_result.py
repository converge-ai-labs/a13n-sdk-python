from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_result_status import DirectResultStatus
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.direct_result_result_type_0 import DirectResultResultType0


T = TypeVar("T", bound="DirectResult")


@_attrs_define(repr=False)
class DirectResult:
    """
    Attributes:
        call_id (str):
        status (DirectResultStatus):
        reason (None | str | Omit):
        result (DirectResultResultType0 | None | Omit):
    """

    call_id: str
    status: DirectResultStatus
    reason: str | Omit | None = OMIT
    result: DirectResultResultType0 | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.direct_result_result_type_0 import DirectResultResultType0

        call_id = self.call_id

        status = self.status.value

        reason: str | Omit | None
        if isinstance(self.reason, Omit):
            reason = OMIT
        else:
            reason = self.reason

        result: dict[str, Any] | Omit | None
        if isinstance(self.result, Omit):
            result = OMIT
        elif isinstance(self.result, DirectResultResultType0):
            result = self.result.to_dict()
        else:
            result = self.result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "call_id": call_id,
                "status": status,
            }
        )
        if reason is not OMIT:
            field_dict["reason"] = reason
        if result is not OMIT:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_result_result_type_0 import DirectResultResultType0

        d = dict(src_dict)
        call_id = d.pop("call_id")

        status = DirectResultStatus(d.pop("status"))

        def _parse_reason(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        reason = _parse_reason(d.pop("reason", OMIT))

        def _parse_result(data: object) -> DirectResultResultType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = DirectResultResultType0.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DirectResultResultType0 | Omit | None, data)

        result = _parse_result(d.pop("result", OMIT))

        direct_result = cls(
            call_id=call_id,
            status=status,
            reason=reason,
            result=result,
        )

        direct_result.additional_properties = d
        return direct_result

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
