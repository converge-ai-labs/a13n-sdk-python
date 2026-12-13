from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.typed_query_history import TypedQueryHistory
from ..models.typed_query_metric_type_0 import TypedQueryMetricType0
from ..models.typed_query_metric_type_1 import TypedQueryMetricType1
from ..types import OMIT, Omit

T = TypeVar("T", bound="TypedQuery")


@_attrs_define(repr=False)
class TypedQuery:
    """
    Attributes:
        metric (TypedQueryMetricType0 | TypedQueryMetricType1):
        history (TypedQueryHistory | Omit):
        kind (Literal['metric'] | Omit):
    """

    metric: TypedQueryMetricType0 | TypedQueryMetricType1
    history: TypedQueryHistory | Omit = OMIT
    kind: Literal["metric"] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        metric: str
        if isinstance(self.metric, TypedQueryMetricType0):
            metric = self.metric.value
        else:
            metric = self.metric.value

        history: str | Omit = OMIT
        if not isinstance(self.history, Omit):
            history = self.history.value

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metric": metric,
            }
        )
        if history is not OMIT:
            field_dict["history"] = history
        if kind is not OMIT:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_metric(data: object) -> TypedQueryMetricType0 | TypedQueryMetricType1:
            from a13n._union import choose_union

            branch = choose_union(data, "f2c52b39bbd0")
            if branch == 0:
                if not isinstance(data, str):
                    raise ValueError("Value does not match its Service union branch")
                metric_type_0 = TypedQueryMetricType0(data)

                return metric_type_0
            if branch == 1:
                if not isinstance(data, str):
                    raise ValueError("Value does not match its Service union branch")
                metric_type_1 = TypedQueryMetricType1(data)

                return metric_type_1
            raise ValueError("Value does not match its Service union branch")

        metric = _parse_metric(d.pop("metric"))

        _history = d.pop("history", OMIT)
        history: TypedQueryHistory | Omit
        if isinstance(_history, Omit):
            history = OMIT
        else:
            history = TypedQueryHistory(_history)

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "metric" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["metric"] | Omit, kind)

        typed_query = cls(
            metric=metric,
            history=history,
            kind=kind,
        )

        return typed_query
