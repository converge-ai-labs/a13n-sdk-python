from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.external_target_create_metrics_labels import ExternalTargetCreateMetricsLabels


T = TypeVar("T", bound="ExternalTargetCreate")


@_attrs_define(repr=False)
class ExternalTargetCreate:
    """An envd daemon someone runs, registered by its endpoint and the token it accepts.

    Attributes:
        endpoint (str):
        token (str):
        metrics_data_source_id (None | str | Omit):
        metrics_labels (ExternalTargetCreateMetricsLabels | Omit):
        name (None | str | Omit):
    """

    endpoint: str
    token: str
    metrics_data_source_id: str | Omit | None = OMIT
    metrics_labels: ExternalTargetCreateMetricsLabels | Omit = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        endpoint = self.endpoint

        token = self.token

        metrics_data_source_id: str | Omit | None
        if isinstance(self.metrics_data_source_id, Omit):
            metrics_data_source_id = OMIT
        else:
            metrics_data_source_id = self.metrics_data_source_id

        metrics_labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.metrics_labels, Omit):
            metrics_labels = self.metrics_labels.to_dict()

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "endpoint": endpoint,
                "token": token,
            }
        )
        if metrics_data_source_id is not OMIT:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if metrics_labels is not OMIT:
            field_dict["metrics_labels"] = metrics_labels
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_target_create_metrics_labels import ExternalTargetCreateMetricsLabels

        d = dict(src_dict)
        endpoint = d.pop("endpoint")

        token = d.pop("token")

        def _parse_metrics_data_source_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        metrics_data_source_id = _parse_metrics_data_source_id(d.pop("metrics_data_source_id", OMIT))

        _metrics_labels = d.pop("metrics_labels", OMIT)
        metrics_labels: ExternalTargetCreateMetricsLabels | Omit
        if isinstance(_metrics_labels, Omit):
            metrics_labels = OMIT
        else:
            metrics_labels = ExternalTargetCreateMetricsLabels.from_dict(_metrics_labels)

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        external_target_create = cls(
            endpoint=endpoint,
            token=token,
            metrics_data_source_id=metrics_data_source_id,
            metrics_labels=metrics_labels,
            name=name,
        )

        return external_target_create
