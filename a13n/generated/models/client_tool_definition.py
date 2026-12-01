from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.client_tool_definition_mode import ClientToolDefinitionMode
from ..models.client_tool_definition_permission import ClientToolDefinitionPermission
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.client_tool_definition_metadata import ClientToolDefinitionMetadata
    from ..models.client_tool_definition_parameters_json_schema import ClientToolDefinitionParametersJsonSchema


T = TypeVar("T", bound="ClientToolDefinition")


@_attrs_define(repr=False)
class ClientToolDefinition:
    """Portable model guidance for one externally executed client tool.

    Attributes:
        description (str):
        name (str):
        parameters_json_schema (ClientToolDefinitionParametersJsonSchema):
        instruction (None | str | Omit):
        metadata (ClientToolDefinitionMetadata | Omit):
        mode (ClientToolDefinitionMode | Omit):
        permission (ClientToolDefinitionPermission | Omit):
    """

    description: str
    name: str
    parameters_json_schema: ClientToolDefinitionParametersJsonSchema
    instruction: str | Omit | None = OMIT
    metadata: ClientToolDefinitionMetadata | Omit = OMIT
    mode: ClientToolDefinitionMode | Omit = OMIT
    permission: ClientToolDefinitionPermission | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        name = self.name

        parameters_json_schema = self.parameters_json_schema.to_dict()

        instruction: str | Omit | None
        if isinstance(self.instruction, Omit):
            instruction = OMIT
        else:
            instruction = self.instruction

        metadata: dict[str, Any] | Omit = OMIT
        if not isinstance(self.metadata, Omit):
            metadata = self.metadata.to_dict()

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        permission: str | Omit = OMIT
        if not isinstance(self.permission, Omit):
            permission = self.permission.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "name": name,
                "parameters_json_schema": parameters_json_schema,
            }
        )
        if instruction is not OMIT:
            field_dict["instruction"] = instruction
        if metadata is not OMIT:
            field_dict["metadata"] = metadata
        if mode is not OMIT:
            field_dict["mode"] = mode
        if permission is not OMIT:
            field_dict["permission"] = permission

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.client_tool_definition_metadata import ClientToolDefinitionMetadata
        from ..models.client_tool_definition_parameters_json_schema import (
            ClientToolDefinitionParametersJsonSchema,
        )

        d = dict(src_dict)
        description = d.pop("description")

        name = d.pop("name")

        parameters_json_schema = ClientToolDefinitionParametersJsonSchema.from_dict(d.pop("parameters_json_schema"))

        def _parse_instruction(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        instruction = _parse_instruction(d.pop("instruction", OMIT))

        _metadata = d.pop("metadata", OMIT)
        metadata: ClientToolDefinitionMetadata | Omit
        if isinstance(_metadata, Omit):
            metadata = OMIT
        else:
            metadata = ClientToolDefinitionMetadata.from_dict(_metadata)

        _mode = d.pop("mode", OMIT)
        mode: ClientToolDefinitionMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = ClientToolDefinitionMode(_mode)

        _permission = d.pop("permission", OMIT)
        permission: ClientToolDefinitionPermission | Omit
        if isinstance(_permission, Omit):
            permission = OMIT
        else:
            permission = ClientToolDefinitionPermission(_permission)

        client_tool_definition = cls(
            description=description,
            name=name,
            parameters_json_schema=parameters_json_schema,
            instruction=instruction,
            metadata=metadata,
            mode=mode,
            permission=permission,
        )

        return client_tool_definition
