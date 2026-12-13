from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.failed import Failed
    from ..models.returned import Returned


T = TypeVar("T", bound="ResumeCalls")


@_attrs_define(repr=False)
class ResumeCalls:
    additional_properties: dict[str, Failed | Returned] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.returned import Returned

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, Returned):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failed import Failed
        from ..models.returned import Returned

        d = dict(src_dict)
        resume_calls = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> Failed | Returned:
                from a13n._union import choose_union

                branch = choose_union(data, "68caed930d8c")
                if branch == 0:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_call_result_type_0 = Returned.from_dict(data)

                    return componentsschemas_call_result_type_0
                if branch == 1:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_call_result_type_1 = Failed.from_dict(data)

                    return componentsschemas_call_result_type_1
                raise ValueError("Value does not match its Service union branch")

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        resume_calls.additional_properties = additional_properties
        return resume_calls

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Failed | Returned:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Failed | Returned) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
