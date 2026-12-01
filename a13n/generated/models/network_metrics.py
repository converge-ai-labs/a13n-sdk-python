from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.network_metrics_interfaces import NetworkMetricsInterfaces


T = TypeVar("T", bound="NetworkMetrics")


@_attrs_define(repr=False)
class NetworkMetrics:
    """
    Attributes:
        truncated (bool):
        interfaces (NetworkMetricsInterfaces | Omit):
    """

    truncated: bool
    interfaces: NetworkMetricsInterfaces | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        truncated = self.truncated

        interfaces: dict[str, Any] | Omit = OMIT
        if not isinstance(self.interfaces, Omit):
            interfaces = self.interfaces.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "truncated": truncated,
            }
        )
        if interfaces is not OMIT:
            field_dict["interfaces"] = interfaces

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_metrics_interfaces import NetworkMetricsInterfaces

        d = dict(src_dict)
        truncated = d.pop("truncated")

        _interfaces = d.pop("interfaces", OMIT)
        interfaces: NetworkMetricsInterfaces | Omit
        if isinstance(_interfaces, Omit):
            interfaces = OMIT
        else:
            interfaces = NetworkMetricsInterfaces.from_dict(_interfaces)

        network_metrics = cls(
            truncated=truncated,
            interfaces=interfaces,
        )

        return network_metrics
