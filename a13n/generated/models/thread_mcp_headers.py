from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.thread_mcp_headers_additional_property import ThreadMcpHeadersAdditionalProperty


T = TypeVar("T", bound="ThreadMcpHeaders")


@_attrs_define(repr=False)
class ThreadMcpHeaders:
    additional_properties: dict[str, ThreadMcpHeadersAdditionalProperty] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.thread_mcp_headers_additional_property import ThreadMcpHeadersAdditionalProperty

        d = dict(src_dict)
        thread_mcp_headers = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ThreadMcpHeadersAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        thread_mcp_headers.additional_properties = additional_properties
        return thread_mcp_headers

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ThreadMcpHeadersAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ThreadMcpHeadersAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
