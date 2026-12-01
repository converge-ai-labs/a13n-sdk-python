from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.agent_override_output import AgentOverrideOutput
    from ..models.execution_override import ExecutionOverride
    from ..models.existing_run_environment_output import ExistingRunEnvironmentOutput
    from ..models.fresh_run_environment_output import FreshRunEnvironmentOutput
    from ..models.no_primary_environment import NoPrimaryEnvironment
    from ..models.request_context import RequestContext
    from ..models.run_configuration_output import RunConfigurationOutput
    from ..models.run_options_output_labels import RunOptionsOutputLabels
    from ..models.usage_limit import UsageLimit


T = TypeVar("T", bound="RunOptionsOutput")


@_attrs_define(repr=False)
class RunOptionsOutput:
    """What a message may choose for the run it starts. A steer joins a run with the defaults or equal options.

    Attributes:
        configuration (None | RunConfigurationOutput | Omit):
        context (None | RequestContext | Omit):
        environment (ExistingRunEnvironmentOutput | FreshRunEnvironmentOutput | None | NoPrimaryEnvironment | Omit):
        execution (ExecutionOverride | None | Omit):
        labels (RunOptionsOutputLabels | Omit):
        max_usage (None | Omit | UsageLimit):
        overrides (AgentOverrideOutput | None | Omit):
    """

    configuration: RunConfigurationOutput | Omit | None = OMIT
    context: RequestContext | Omit | None = OMIT
    environment: ExistingRunEnvironmentOutput | FreshRunEnvironmentOutput | NoPrimaryEnvironment | Omit | None = OMIT
    execution: ExecutionOverride | Omit | None = OMIT
    labels: RunOptionsOutputLabels | Omit = OMIT
    max_usage: Omit | UsageLimit | None = OMIT
    overrides: AgentOverrideOutput | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_override_output import AgentOverrideOutput
        from ..models.execution_override import ExecutionOverride
        from ..models.existing_run_environment_output import ExistingRunEnvironmentOutput
        from ..models.fresh_run_environment_output import FreshRunEnvironmentOutput
        from ..models.no_primary_environment import NoPrimaryEnvironment
        from ..models.request_context import RequestContext
        from ..models.run_configuration_output import RunConfigurationOutput
        from ..models.usage_limit import UsageLimit

        configuration: dict[str, Any] | Omit | None
        if isinstance(self.configuration, Omit):
            configuration = OMIT
        elif isinstance(self.configuration, RunConfigurationOutput):
            configuration = self.configuration.to_dict()
        else:
            configuration = self.configuration

        context: dict[str, Any] | Omit | None
        if isinstance(self.context, Omit):
            context = OMIT
        elif isinstance(self.context, RequestContext):
            context = self.context.to_dict()
        else:
            context = self.context

        environment: dict[str, Any] | Omit | None
        if isinstance(self.environment, Omit):
            environment = OMIT
        elif isinstance(self.environment, FreshRunEnvironmentOutput):
            environment = self.environment.to_dict()
        elif isinstance(self.environment, ExistingRunEnvironmentOutput):
            environment = self.environment.to_dict()
        elif isinstance(self.environment, NoPrimaryEnvironment):
            environment = self.environment.to_dict()
        else:
            environment = self.environment

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        max_usage: dict[str, Any] | Omit | None
        if isinstance(self.max_usage, Omit):
            max_usage = OMIT
        elif isinstance(self.max_usage, UsageLimit):
            max_usage = self.max_usage.to_dict()
        else:
            max_usage = self.max_usage

        overrides: dict[str, Any] | Omit | None
        if isinstance(self.overrides, Omit):
            overrides = OMIT
        elif isinstance(self.overrides, AgentOverrideOutput):
            overrides = self.overrides.to_dict()
        else:
            overrides = self.overrides

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if configuration is not OMIT:
            field_dict["configuration"] = configuration
        if context is not OMIT:
            field_dict["context"] = context
        if environment is not OMIT:
            field_dict["environment"] = environment
        if execution is not OMIT:
            field_dict["execution"] = execution
        if labels is not OMIT:
            field_dict["labels"] = labels
        if max_usage is not OMIT:
            field_dict["max_usage"] = max_usage
        if overrides is not OMIT:
            field_dict["overrides"] = overrides

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_override_output import AgentOverrideOutput
        from ..models.execution_override import ExecutionOverride
        from ..models.existing_run_environment_output import ExistingRunEnvironmentOutput
        from ..models.fresh_run_environment_output import FreshRunEnvironmentOutput
        from ..models.no_primary_environment import NoPrimaryEnvironment
        from ..models.request_context import RequestContext
        from ..models.run_configuration_output import RunConfigurationOutput
        from ..models.run_options_output_labels import RunOptionsOutputLabels
        from ..models.usage_limit import UsageLimit

        d = dict(src_dict)

        def _parse_configuration(data: object) -> RunConfigurationOutput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                configuration_type_0 = RunConfigurationOutput.from_dict(data)

                return configuration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RunConfigurationOutput | Omit | None, data)

        configuration = _parse_configuration(d.pop("configuration", OMIT))

        def _parse_context(data: object) -> RequestContext | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = RequestContext.from_dict(data)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RequestContext | Omit | None, data)

        context = _parse_context(d.pop("context", OMIT))

        def _parse_environment(
            data: object,
        ) -> ExistingRunEnvironmentOutput | FreshRunEnvironmentOutput | NoPrimaryEnvironment | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_run_environment_output_type_0 = FreshRunEnvironmentOutput.from_dict(data)

                return componentsschemas_run_environment_output_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_run_environment_output_type_1 = ExistingRunEnvironmentOutput.from_dict(data)

                return componentsschemas_run_environment_output_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_run_environment_output_type_2 = NoPrimaryEnvironment.from_dict(data)

                return componentsschemas_run_environment_output_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ExistingRunEnvironmentOutput | FreshRunEnvironmentOutput | NoPrimaryEnvironment | Omit | None, data
            )

        environment = _parse_environment(d.pop("environment", OMIT))

        def _parse_execution(data: object) -> ExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                execution_type_0 = ExecutionOverride.from_dict(data)

                return execution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionOverride | Omit | None, data)

        execution = _parse_execution(d.pop("execution", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: RunOptionsOutputLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = RunOptionsOutputLabels.from_dict(_labels)

        def _parse_max_usage(data: object) -> Omit | UsageLimit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                max_usage_type_0 = UsageLimit.from_dict(data)

                return max_usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Omit | UsageLimit | None, data)

        max_usage = _parse_max_usage(d.pop("max_usage", OMIT))

        def _parse_overrides(data: object) -> AgentOverrideOutput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                overrides_type_0 = AgentOverrideOutput.from_dict(data)

                return overrides_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentOverrideOutput | Omit | None, data)

        overrides = _parse_overrides(d.pop("overrides", OMIT))

        run_options_output = cls(
            configuration=configuration,
            context=context,
            environment=environment,
            execution=execution,
            labels=labels,
            max_usage=max_usage,
            overrides=overrides,
        )

        return run_options_output
