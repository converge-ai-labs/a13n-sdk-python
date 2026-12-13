from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.panel_unit import PanelUnit
from ..models.panel_visualization import PanelVisualization
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.position import Position
    from ..models.prom_ql_query import PromQLQuery
    from ..models.typed_query import TypedQuery


T = TypeVar("T", bound="Panel")


@_attrs_define(repr=False)
class Panel:
    """
    Attributes:
        id (str):
        position (Position):
        queries (list[PromQLQuery | TypedQuery]):
        title (str):
        description (str | Omit):
        legend (bool | Omit):
        unit (PanelUnit | Omit):
        visualization (PanelVisualization | Omit):
    """

    id: str
    position: Position
    queries: list[PromQLQuery | TypedQuery]
    title: str
    description: str | Omit = OMIT
    legend: bool | Omit = OMIT
    unit: PanelUnit | Omit = OMIT
    visualization: PanelVisualization | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.typed_query import TypedQuery

        id = self.id

        position = self.position.to_dict()

        queries = []
        for queries_item_data in self.queries:
            queries_item: dict[str, Any]
            if isinstance(queries_item_data, TypedQuery):
                queries_item = queries_item_data.to_dict()
            else:
                queries_item = queries_item_data.to_dict()

            queries.append(queries_item)

        title = self.title

        description = self.description

        legend = self.legend

        unit: str | Omit = OMIT
        if not isinstance(self.unit, Omit):
            unit = self.unit.value

        visualization: str | Omit = OMIT
        if not isinstance(self.visualization, Omit):
            visualization = self.visualization.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "position": position,
                "queries": queries,
                "title": title,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if legend is not OMIT:
            field_dict["legend"] = legend
        if unit is not OMIT:
            field_dict["unit"] = unit
        if visualization is not OMIT:
            field_dict["visualization"] = visualization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.position import Position
        from ..models.prom_ql_query import PromQLQuery
        from ..models.typed_query import TypedQuery

        d = dict(src_dict)
        id = d.pop("id")

        position = Position.from_dict(d.pop("position"))

        queries = []
        _queries = d.pop("queries")
        for queries_item_data in _queries:

            def _parse_queries_item(data: object) -> PromQLQuery | TypedQuery:
                from a13n._union import choose_union

                branch = choose_union(data, "494a89adb0fc")
                if branch == 0:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_panel_query_type_0 = TypedQuery.from_dict(data)

                    return componentsschemas_panel_query_type_0
                if branch == 1:
                    if not isinstance(data, dict):
                        raise ValueError("Value does not match its Service union branch")
                    componentsschemas_panel_query_type_1 = PromQLQuery.from_dict(data)

                    return componentsschemas_panel_query_type_1
                raise ValueError("Value does not match its Service union branch")

            queries_item = _parse_queries_item(queries_item_data)

            queries.append(queries_item)

        title = d.pop("title")

        description = d.pop("description", OMIT)

        legend = d.pop("legend", OMIT)

        _unit = d.pop("unit", OMIT)
        unit: PanelUnit | Omit
        if isinstance(_unit, Omit):
            unit = OMIT
        else:
            unit = PanelUnit(_unit)

        _visualization = d.pop("visualization", OMIT)
        visualization: PanelVisualization | Omit
        if isinstance(_visualization, Omit):
            visualization = OMIT
        else:
            visualization = PanelVisualization(_visualization)

        panel = cls(
            id=id,
            position=position,
            queries=queries,
            title=title,
            description=description,
            legend=legend,
            unit=unit,
            visualization=visualization,
        )

        return panel
