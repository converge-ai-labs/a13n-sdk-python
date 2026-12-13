from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.any_change_trigger import AnyChangeTrigger
    from ..models.automatic_organization_history import AutomaticOrganizationHistory
    from ..models.change_count_trigger import ChangeCountTrigger


T = TypeVar("T", bound="OrganizationPolicy")


@_attrs_define(repr=False)
class OrganizationPolicy:
    """
    Attributes:
        check_interval_seconds (int | Omit):
        cooldown_seconds (int | Omit):
        enabled (bool | Omit):
        history (AutomaticOrganizationHistory | None | Omit):
        instructions (None | str | Omit):
        model (None | str | Omit):
        trigger (AnyChangeTrigger | ChangeCountTrigger | Omit):
    """

    check_interval_seconds: int | Omit = OMIT
    cooldown_seconds: int | Omit = OMIT
    enabled: bool | Omit = OMIT
    history: AutomaticOrganizationHistory | Omit | None = OMIT
    instructions: str | Omit | None = OMIT
    model: str | Omit | None = OMIT
    trigger: AnyChangeTrigger | ChangeCountTrigger | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.any_change_trigger import AnyChangeTrigger
        from ..models.automatic_organization_history import AutomaticOrganizationHistory

        check_interval_seconds = self.check_interval_seconds

        cooldown_seconds = self.cooldown_seconds

        enabled = self.enabled

        history: dict[str, Any] | Omit | None
        if isinstance(self.history, Omit):
            history = OMIT
        elif isinstance(self.history, AutomaticOrganizationHistory):
            history = self.history.to_dict()
        else:
            history = self.history

        instructions: str | Omit | None
        if isinstance(self.instructions, Omit):
            instructions = OMIT
        else:
            instructions = self.instructions

        model: str | Omit | None
        if isinstance(self.model, Omit):
            model = OMIT
        else:
            model = self.model

        trigger: dict[str, Any] | Omit
        if isinstance(self.trigger, Omit):
            trigger = OMIT
        elif isinstance(self.trigger, AnyChangeTrigger):
            trigger = self.trigger.to_dict()
        else:
            trigger = self.trigger.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if check_interval_seconds is not OMIT:
            field_dict["check_interval_seconds"] = check_interval_seconds
        if cooldown_seconds is not OMIT:
            field_dict["cooldown_seconds"] = cooldown_seconds
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if history is not OMIT:
            field_dict["history"] = history
        if instructions is not OMIT:
            field_dict["instructions"] = instructions
        if model is not OMIT:
            field_dict["model"] = model
        if trigger is not OMIT:
            field_dict["trigger"] = trigger

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.any_change_trigger import AnyChangeTrigger
        from ..models.automatic_organization_history import AutomaticOrganizationHistory
        from ..models.change_count_trigger import ChangeCountTrigger

        d = dict(src_dict)
        check_interval_seconds = d.pop("check_interval_seconds", OMIT)

        cooldown_seconds = d.pop("cooldown_seconds", OMIT)

        enabled = d.pop("enabled", OMIT)

        def _parse_history(data: object) -> AutomaticOrganizationHistory | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            history_type_0 = AutomaticOrganizationHistory.from_dict(data)

            return history_type_0

        history = _parse_history(d.pop("history", OMIT))

        def _parse_instructions(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        instructions = _parse_instructions(d.pop("instructions", OMIT))

        def _parse_model(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        model = _parse_model(d.pop("model", OMIT))

        def _parse_trigger(data: object) -> AnyChangeTrigger | ChangeCountTrigger | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "bfc91e005410")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                trigger_type_0 = AnyChangeTrigger.from_dict(data)

                return trigger_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                trigger_type_1 = ChangeCountTrigger.from_dict(data)

                return trigger_type_1
            raise ValueError("Value does not match its Service union branch")

        trigger = _parse_trigger(d.pop("trigger", OMIT))

        organization_policy = cls(
            check_interval_seconds=check_interval_seconds,
            cooldown_seconds=cooldown_seconds,
            enabled=enabled,
            history=history,
            instructions=instructions,
            model=model,
            trigger=trigger,
        )

        return organization_policy
