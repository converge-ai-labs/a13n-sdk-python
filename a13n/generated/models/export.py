from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.export_protocol import ExportProtocol
from ..types import OMIT, Omit

T = TypeVar("T", bound="Export")


@_attrs_define(repr=False)
class Export:
    """
    Attributes:
        endpoint (str):
        interval_seconds (int | Omit):
        protocol (ExportProtocol | Omit):
    """

    endpoint: str
    interval_seconds: int | Omit = OMIT
    protocol: ExportProtocol | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        endpoint = self.endpoint

        interval_seconds = self.interval_seconds

        protocol: str | Omit = OMIT
        if not isinstance(self.protocol, Omit):
            protocol = self.protocol.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "endpoint": endpoint,
            }
        )
        if interval_seconds is not OMIT:
            field_dict["interval_seconds"] = interval_seconds
        if protocol is not OMIT:
            field_dict["protocol"] = protocol

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        endpoint = d.pop("endpoint")

        interval_seconds = d.pop("interval_seconds", OMIT)

        _protocol = d.pop("protocol", OMIT)
        protocol: ExportProtocol | Omit
        if isinstance(_protocol, Omit):
            protocol = OMIT
        else:
            protocol = ExportProtocol(_protocol)

        export = cls(
            endpoint=endpoint,
            interval_seconds=interval_seconds,
            protocol=protocol,
        )

        return export
