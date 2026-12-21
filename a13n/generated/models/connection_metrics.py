from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.connection_metrics_tcp_states import ConnectionMetricsTcpStates


T = TypeVar("T", bound="ConnectionMetrics")


@_attrs_define(repr=False)
class ConnectionMetrics:
    """
    Attributes:
        tcp_states (ConnectionMetricsTcpStates | Omit):
        tcp_total (int | None | Omit):
        udp_sockets (int | None | Omit):
    """

    tcp_states: ConnectionMetricsTcpStates | Omit = OMIT
    tcp_total: int | Omit | None = OMIT
    udp_sockets: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tcp_states: dict[str, Any] | Omit = OMIT
        if not isinstance(self.tcp_states, Omit):
            tcp_states = self.tcp_states.to_dict()

        tcp_total: int | Omit | None
        if isinstance(self.tcp_total, Omit):
            tcp_total = OMIT
        else:
            tcp_total = self.tcp_total

        udp_sockets: int | Omit | None
        if isinstance(self.udp_sockets, Omit):
            udp_sockets = OMIT
        else:
            udp_sockets = self.udp_sockets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tcp_states is not OMIT:
            field_dict["tcp_states"] = tcp_states
        if tcp_total is not OMIT:
            field_dict["tcp_total"] = tcp_total
        if udp_sockets is not OMIT:
            field_dict["udp_sockets"] = udp_sockets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_metrics_tcp_states import ConnectionMetricsTcpStates

        d = dict(src_dict)
        _tcp_states = d.pop("tcp_states", OMIT)
        tcp_states: ConnectionMetricsTcpStates | Omit
        if isinstance(_tcp_states, Omit):
            tcp_states = OMIT
        else:
            tcp_states = ConnectionMetricsTcpStates.from_dict(_tcp_states)

        def _parse_tcp_total(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        tcp_total = _parse_tcp_total(d.pop("tcp_total", OMIT))

        def _parse_udp_sockets(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        udp_sockets = _parse_udp_sockets(d.pop("udp_sockets", OMIT))

        connection_metrics = cls(
            tcp_states=tcp_states,
            tcp_total=tcp_total,
            udp_sockets=udp_sockets,
        )

        connection_metrics.additional_properties = d
        return connection_metrics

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
