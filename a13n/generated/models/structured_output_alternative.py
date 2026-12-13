from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.structured_output_alternative_resources import StructuredOutputAlternativeResources
    from ..models.structured_output_alternative_schema import StructuredOutputAlternativeSchema


T = TypeVar("T", bound="StructuredOutputAlternative")


@_attrs_define(repr=False)
class StructuredOutputAlternative:
    """
    Attributes:
        kind (Literal['structured']):
        name (str):
        schema (StructuredOutputAlternativeSchema):
        description (None | str | Omit):
        resources (StructuredOutputAlternativeResources | Omit):
    """

    kind: Literal["structured"]
    name: str
    schema: StructuredOutputAlternativeSchema
    description: str | Omit | None = OMIT
    resources: StructuredOutputAlternativeResources | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        name = self.name

        schema = self.schema.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        resources: dict[str, Any] | Omit = OMIT
        if not isinstance(self.resources, Omit):
            resources = self.resources.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "schema": schema,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if resources is not OMIT:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.structured_output_alternative_resources import (
            StructuredOutputAlternativeResources,
        )
        from ..models.structured_output_alternative_schema import StructuredOutputAlternativeSchema

        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "structured" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["structured"], kind)

        name = d.pop("name")

        schema = StructuredOutputAlternativeSchema.from_dict(d.pop("schema"))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _resources = d.pop("resources", OMIT)
        resources: StructuredOutputAlternativeResources | Omit
        if isinstance(_resources, Omit):
            resources = OMIT
        else:
            resources = StructuredOutputAlternativeResources.from_dict(_resources)

        structured_output_alternative = cls(
            kind=kind,
            name=name,
            schema=schema,
            description=description,
            resources=resources,
        )

        return structured_output_alternative
