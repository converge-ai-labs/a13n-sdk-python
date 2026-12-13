from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.environment_query_history import EnvironmentQueryHistory
from ..models.environment_query_metric_type_0 import EnvironmentQueryMetricType0
from ..models.environment_query_metric_type_1 import EnvironmentQueryMetricType1
from ..types import OMIT, Omit

T = TypeVar("T", bound="EnvironmentQuery")


@_attrs_define(repr=False)
class EnvironmentQuery:
    """
    Attributes:
        end (float):
        metric (EnvironmentQueryMetricType0 | EnvironmentQueryMetricType1):
        start (float):
        step (float):
        history (EnvironmentQueryHistory | Omit):
        include_snapshot (bool | Omit):
    """

    end: float
    metric: EnvironmentQueryMetricType0 | EnvironmentQueryMetricType1
    start: float
    step: float
    history: EnvironmentQueryHistory | Omit = OMIT
    include_snapshot: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        metric: str
        if isinstance(self.metric, EnvironmentQueryMetricType0):
            metric = self.metric.value
        else:
            metric = self.metric.value

        start = self.start

        step = self.step

        history: str | Omit = OMIT
        if not isinstance(self.history, Omit):
            history = self.history.value

        include_snapshot = self.include_snapshot

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "end": end,
                "metric": metric,
                "start": start,
                "step": step,
            }
        )
        if history is not OMIT:
            field_dict["history"] = history
        if include_snapshot is not OMIT:
            field_dict["include_snapshot"] = include_snapshot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end = d.pop("end")

        def _parse_metric(data: object) -> EnvironmentQueryMetricType0 | EnvironmentQueryMetricType1:
            from a13n._union import choose_union

            branch = choose_union(data, "f2c52b39bbd0")
            if branch == 0:
                if not isinstance(data, str):
                    raise ValueError("Value does not match its Service union branch")
                metric_type_0 = EnvironmentQueryMetricType0(data)

                return metric_type_0
            if branch == 1:
                if not isinstance(data, str):
                    raise ValueError("Value does not match its Service union branch")
                metric_type_1 = EnvironmentQueryMetricType1(data)

                return metric_type_1
            raise ValueError("Value does not match its Service union branch")

        metric = _parse_metric(d.pop("metric"))

        start = d.pop("start")

        step = d.pop("step")

        _history = d.pop("history", OMIT)
        history: EnvironmentQueryHistory | Omit
        if isinstance(_history, Omit):
            history = OMIT
        else:
            history = EnvironmentQueryHistory(_history)

        include_snapshot = d.pop("include_snapshot", OMIT)

        environment_query = cls(
            end=end,
            metric=metric,
            start=start,
            step=step,
            history=history,
            include_snapshot=include_snapshot,
        )

        return environment_query
