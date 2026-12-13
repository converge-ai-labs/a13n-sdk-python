from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.client_output_alternative_resources import ClientOutputAlternativeResources
    from ..models.client_output_alternative_schema import ClientOutputAlternativeSchema


T = TypeVar("T", bound="ClientOutputAlternative")


@_attrs_define(repr=False)
class ClientOutputAlternative:
    """
    Attributes:
        kind (Literal['client_tool']):
        name (str):
        schema (ClientOutputAlternativeSchema):
        description (None | str | Omit):
        mode (Literal['blocking'] | Omit):
        resources (ClientOutputAlternativeResources | Omit):
    """

    kind: Literal["client_tool"]
    name: str
    schema: ClientOutputAlternativeSchema
    description: str | Omit | None = OMIT
    mode: Literal["blocking"] | Omit = OMIT
    resources: ClientOutputAlternativeResources | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        name = self.name

        schema = self.schema.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        mode = self.mode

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
        if mode is not OMIT:
            field_dict["mode"] = mode
        if resources is not OMIT:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.client_output_alternative_resources import ClientOutputAlternativeResources
        from ..models.client_output_alternative_schema import ClientOutputAlternativeSchema

        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "client_tool" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["client_tool"], kind)

        name = d.pop("name")

        schema = ClientOutputAlternativeSchema.from_dict(d.pop("schema"))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        mode = d.pop("mode", OMIT)
        if not isinstance(mode, Omit) and (mode != "blocking" or type(mode) is not str):
            raise ValueError("mode does not match its Service const")
        mode = cast(Literal["blocking"] | Omit, mode)

        _resources = d.pop("resources", OMIT)
        resources: ClientOutputAlternativeResources | Omit
        if isinstance(_resources, Omit):
            resources = OMIT
        else:
            resources = ClientOutputAlternativeResources.from_dict(_resources)

        client_output_alternative = cls(
            kind=kind,
            name=name,
            schema=schema,
            description=description,
            mode=mode,
            resources=resources,
        )

        return client_output_alternative
