from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.collection import Collection
from ..models.collector import Collector
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.export import Export
    from ..models.query import Query


T = TypeVar("T", bound="Configuration")


@_attrs_define(repr=False)
class Configuration:
    """
    Attributes:
        collection (Collection):
        collector (Collector | None | Omit):
        export (Export | None | Omit):
        query (None | Query | Omit):
    """

    collection: Collection
    collector: Collector | Omit | None = OMIT
    export: Export | Omit | None = OMIT
    query: Query | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.export import Export
        from ..models.query import Query

        collection = self.collection.value

        collector: str | Omit | None
        if isinstance(self.collector, Omit):
            collector = OMIT
        elif isinstance(self.collector, Collector):
            collector = self.collector.value
        else:
            collector = self.collector

        export: dict[str, Any] | Omit | None
        if isinstance(self.export, Omit):
            export = OMIT
        elif isinstance(self.export, Export):
            export = self.export.to_dict()
        else:
            export = self.export

        query: dict[str, Any] | Omit | None
        if isinstance(self.query, Omit):
            query = OMIT
        elif isinstance(self.query, Query):
            query = self.query.to_dict()
        else:
            query = self.query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "collection": collection,
            }
        )
        if collector is not OMIT:
            field_dict["collector"] = collector
        if export is not OMIT:
            field_dict["export"] = export
        if query is not OMIT:
            field_dict["query"] = query

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.export import Export
        from ..models.query import Query

        d = dict(src_dict)
        collection = Collection(d.pop("collection"))

        def _parse_collector(data: object) -> Collector | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            collector_type_0 = Collector(data)

            return collector_type_0

        collector = _parse_collector(d.pop("collector", OMIT))

        def _parse_export(data: object) -> Export | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            export_type_0 = Export.from_dict(data)

            return export_type_0

        export = _parse_export(d.pop("export", OMIT))

        def _parse_query(data: object) -> Query | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            query_type_0 = Query.from_dict(data)

            return query_type_0

        query = _parse_query(d.pop("query", OMIT))

        configuration = cls(
            collection=collection,
            collector=collector,
            export=export,
            query=query,
        )

        return configuration
