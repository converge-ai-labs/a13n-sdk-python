from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.filesystem_metrics import FilesystemMetrics


T = TypeVar("T", bound="FilesystemObservation")


@_attrs_define(repr=False)
class FilesystemObservation:
    """
    Attributes:
        metrics (FilesystemMetrics | None | Omit):
    """

    metrics: FilesystemMetrics | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.filesystem_metrics import FilesystemMetrics

        metrics: dict[str, Any] | Omit | None
        if isinstance(self.metrics, Omit):
            metrics = OMIT
        elif isinstance(self.metrics, FilesystemMetrics):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if metrics is not OMIT:
            field_dict["metrics"] = metrics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.filesystem_metrics import FilesystemMetrics

        d = dict(src_dict)

        def _parse_metrics(data: object) -> FilesystemMetrics | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            metrics_type_0 = FilesystemMetrics.from_dict(data)

            return metrics_type_0

        metrics = _parse_metrics(d.pop("metrics", OMIT))

        filesystem_observation = cls(
            metrics=metrics,
        )

        return filesystem_observation
