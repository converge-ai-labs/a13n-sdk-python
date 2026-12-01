from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.child_environment_policy import ChildEnvironmentPolicy
    from ..models.delegation_context_policy import DelegationContextPolicy
    from ..models.usage_limits_output import UsageLimitsOutput


T = TypeVar("T", bound="SubagentSelectionOutput")


@_attrs_define(repr=False)
class SubagentSelectionOutput:
    """
    Attributes:
        agent_id (str):
        context (DelegationContextPolicy | Omit):
        description (None | str | Omit):
        environment (ChildEnvironmentPolicy | Omit): What a child run mounts: no environment, the parent's, or a new
            one from `template_id`.
        revision_id (None | str | Omit):
        usage_limits (None | Omit | UsageLimitsOutput):
    """

    agent_id: str
    context: DelegationContextPolicy | Omit = OMIT
    description: str | Omit | None = OMIT
    environment: ChildEnvironmentPolicy | Omit = OMIT
    revision_id: str | Omit | None = OMIT
    usage_limits: Omit | UsageLimitsOutput | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.usage_limits_output import UsageLimitsOutput

        agent_id = self.agent_id

        context: dict[str, Any] | Omit = OMIT
        if not isinstance(self.context, Omit):
            context = self.context.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        environment: dict[str, Any] | Omit = OMIT
        if not isinstance(self.environment, Omit):
            environment = self.environment.to_dict()

        revision_id: str | Omit | None
        if isinstance(self.revision_id, Omit):
            revision_id = OMIT
        else:
            revision_id = self.revision_id

        usage_limits: dict[str, Any] | Omit | None
        if isinstance(self.usage_limits, Omit):
            usage_limits = OMIT
        elif isinstance(self.usage_limits, UsageLimitsOutput):
            usage_limits = self.usage_limits.to_dict()
        else:
            usage_limits = self.usage_limits

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
            }
        )
        if context is not OMIT:
            field_dict["context"] = context
        if description is not OMIT:
            field_dict["description"] = description
        if environment is not OMIT:
            field_dict["environment"] = environment
        if revision_id is not OMIT:
            field_dict["revision_id"] = revision_id
        if usage_limits is not OMIT:
            field_dict["usage_limits"] = usage_limits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.child_environment_policy import ChildEnvironmentPolicy
        from ..models.delegation_context_policy import DelegationContextPolicy
        from ..models.usage_limits_output import UsageLimitsOutput

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        _context = d.pop("context", OMIT)
        context: DelegationContextPolicy | Omit
        if isinstance(_context, Omit):
            context = OMIT
        else:
            context = DelegationContextPolicy.from_dict(_context)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _environment = d.pop("environment", OMIT)
        environment: ChildEnvironmentPolicy | Omit
        if isinstance(_environment, Omit):
            environment = OMIT
        else:
            environment = ChildEnvironmentPolicy.from_dict(_environment)

        def _parse_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        revision_id = _parse_revision_id(d.pop("revision_id", OMIT))

        def _parse_usage_limits(data: object) -> Omit | UsageLimitsOutput | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_limits_type_0 = UsageLimitsOutput.from_dict(data)

                return usage_limits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Omit | UsageLimitsOutput | None, data)

        usage_limits = _parse_usage_limits(d.pop("usage_limits", OMIT))

        subagent_selection_output = cls(
            agent_id=agent_id,
            context=context,
            description=description,
            environment=environment,
            revision_id=revision_id,
            usage_limits=usage_limits,
        )

        return subagent_selection_output
