from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="NetworkInterfaceMetrics")


@_attrs_define(repr=False)
class NetworkInterfaceMetrics:
    """
    Attributes:
        identity (str):
        receive_drops (int | None | Omit):
        receive_errors (int | None | Omit):
        received_bytes (int | None | Omit):
        received_packets (int | None | Omit):
        transmit_drops (int | None | Omit):
        transmit_errors (int | None | Omit):
        transmitted_bytes (int | None | Omit):
        transmitted_packets (int | None | Omit):
    """

    identity: str
    receive_drops: int | Omit | None = OMIT
    receive_errors: int | Omit | None = OMIT
    received_bytes: int | Omit | None = OMIT
    received_packets: int | Omit | None = OMIT
    transmit_drops: int | Omit | None = OMIT
    transmit_errors: int | Omit | None = OMIT
    transmitted_bytes: int | Omit | None = OMIT
    transmitted_packets: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity = self.identity

        receive_drops: int | Omit | None
        if isinstance(self.receive_drops, Omit):
            receive_drops = OMIT
        else:
            receive_drops = self.receive_drops

        receive_errors: int | Omit | None
        if isinstance(self.receive_errors, Omit):
            receive_errors = OMIT
        else:
            receive_errors = self.receive_errors

        received_bytes: int | Omit | None
        if isinstance(self.received_bytes, Omit):
            received_bytes = OMIT
        else:
            received_bytes = self.received_bytes

        received_packets: int | Omit | None
        if isinstance(self.received_packets, Omit):
            received_packets = OMIT
        else:
            received_packets = self.received_packets

        transmit_drops: int | Omit | None
        if isinstance(self.transmit_drops, Omit):
            transmit_drops = OMIT
        else:
            transmit_drops = self.transmit_drops

        transmit_errors: int | Omit | None
        if isinstance(self.transmit_errors, Omit):
            transmit_errors = OMIT
        else:
            transmit_errors = self.transmit_errors

        transmitted_bytes: int | Omit | None
        if isinstance(self.transmitted_bytes, Omit):
            transmitted_bytes = OMIT
        else:
            transmitted_bytes = self.transmitted_bytes

        transmitted_packets: int | Omit | None
        if isinstance(self.transmitted_packets, Omit):
            transmitted_packets = OMIT
        else:
            transmitted_packets = self.transmitted_packets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity": identity,
            }
        )
        if receive_drops is not OMIT:
            field_dict["receive_drops"] = receive_drops
        if receive_errors is not OMIT:
            field_dict["receive_errors"] = receive_errors
        if received_bytes is not OMIT:
            field_dict["received_bytes"] = received_bytes
        if received_packets is not OMIT:
            field_dict["received_packets"] = received_packets
        if transmit_drops is not OMIT:
            field_dict["transmit_drops"] = transmit_drops
        if transmit_errors is not OMIT:
            field_dict["transmit_errors"] = transmit_errors
        if transmitted_bytes is not OMIT:
            field_dict["transmitted_bytes"] = transmitted_bytes
        if transmitted_packets is not OMIT:
            field_dict["transmitted_packets"] = transmitted_packets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity = d.pop("identity")

        def _parse_receive_drops(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        receive_drops = _parse_receive_drops(d.pop("receive_drops", OMIT))

        def _parse_receive_errors(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        receive_errors = _parse_receive_errors(d.pop("receive_errors", OMIT))

        def _parse_received_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        received_bytes = _parse_received_bytes(d.pop("received_bytes", OMIT))

        def _parse_received_packets(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        received_packets = _parse_received_packets(d.pop("received_packets", OMIT))

        def _parse_transmit_drops(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        transmit_drops = _parse_transmit_drops(d.pop("transmit_drops", OMIT))

        def _parse_transmit_errors(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        transmit_errors = _parse_transmit_errors(d.pop("transmit_errors", OMIT))

        def _parse_transmitted_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        transmitted_bytes = _parse_transmitted_bytes(d.pop("transmitted_bytes", OMIT))

        def _parse_transmitted_packets(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        transmitted_packets = _parse_transmitted_packets(d.pop("transmitted_packets", OMIT))

        network_interface_metrics = cls(
            identity=identity,
            receive_drops=receive_drops,
            receive_errors=receive_errors,
            received_bytes=received_bytes,
            received_packets=received_packets,
            transmit_drops=transmit_drops,
            transmit_errors=transmit_errors,
            transmitted_bytes=transmitted_bytes,
            transmitted_packets=transmitted_packets,
        )

        network_interface_metrics.additional_properties = d
        return network_interface_metrics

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
