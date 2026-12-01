from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.steering import Steering
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.environment_variables import EnvironmentVariables
    from ..models.tool_execution_override import ToolExecutionOverride


T = TypeVar("T", bound="ExecutionOverride")


@_attrs_define(repr=False)
class ExecutionOverride:
    """Sparse choices: null inherits; Thread PATCH distinguishes omission from null.

    Attributes:
        environment (EnvironmentVariables | None | Omit):
        steering (None | Steering | Omit):
        tools (None | ToolExecutionOverride | Omit):
    """

    environment: EnvironmentVariables | Omit | None = OMIT
    steering: Steering | Omit | None = OMIT
    tools: ToolExecutionOverride | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.environment_variables import EnvironmentVariables
        from ..models.tool_execution_override import ToolExecutionOverride

        environment: dict[str, Any] | Omit | None
        if isinstance(self.environment, Omit):
            environment = OMIT
        elif isinstance(self.environment, EnvironmentVariables):
            environment = self.environment.to_dict()
        else:
            environment = self.environment

        steering: str | Omit | None
        if isinstance(self.steering, Omit):
            steering = OMIT
        elif isinstance(self.steering, Steering):
            steering = self.steering.value
        else:
            steering = self.steering

        tools: dict[str, Any] | Omit | None
        if isinstance(self.tools, Omit):
            tools = OMIT
        elif isinstance(self.tools, ToolExecutionOverride):
            tools = self.tools.to_dict()
        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if environment is not OMIT:
            field_dict["environment"] = environment
        if steering is not OMIT:
            field_dict["steering"] = steering
        if tools is not OMIT:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_variables import EnvironmentVariables
        from ..models.tool_execution_override import ToolExecutionOverride

        d = dict(src_dict)

        def _parse_environment(data: object) -> EnvironmentVariables | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                environment_type_0 = EnvironmentVariables.from_dict(data)

                return environment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnvironmentVariables | Omit | None, data)

        environment = _parse_environment(d.pop("environment", OMIT))

        def _parse_steering(data: object) -> Steering | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                steering_type_0 = Steering(data)

                return steering_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Steering | Omit | None, data)

        steering = _parse_steering(d.pop("steering", OMIT))

        def _parse_tools(data: object) -> ToolExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tools_type_0 = ToolExecutionOverride.from_dict(data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ToolExecutionOverride | Omit | None, data)

        tools = _parse_tools(d.pop("tools", OMIT))

        execution_override = cls(
            environment=environment,
            steering=steering,
            tools=tools,
        )

        return execution_override
