from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.schedule_create_state import ScheduleCreateState
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.cron_schedule import CronSchedule
    from ..models.once_schedule import OnceSchedule
    from ..models.schedule_create_labels import ScheduleCreateLabels
    from ..models.schedule_invocation_input import ScheduleInvocationInput
    from ..models.schedule_target import ScheduleTarget


T = TypeVar("T", bound="ScheduleCreate")


@_attrs_define(repr=False)
class ScheduleCreate:
    """
    Attributes:
        invocation (ScheduleInvocationInput):
        name (str):
        schedule (CronSchedule | OnceSchedule):
        description (None | str | Omit):
        labels (ScheduleCreateLabels | Omit):
        max_lateness_seconds (int | Omit):
        state (ScheduleCreateState | Omit):
        target (ScheduleTarget | Omit): Omitted IDs create a session and, for thread mode, one empty reusable thread.
    """

    invocation: ScheduleInvocationInput
    name: str
    schedule: CronSchedule | OnceSchedule
    description: str | Omit | None = OMIT
    labels: ScheduleCreateLabels | Omit = OMIT
    max_lateness_seconds: int | Omit = OMIT
    state: ScheduleCreateState | Omit = OMIT
    target: ScheduleTarget | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.cron_schedule import CronSchedule

        invocation = self.invocation.to_dict()

        name = self.name

        schedule: dict[str, Any]
        if isinstance(self.schedule, CronSchedule):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        max_lateness_seconds = self.max_lateness_seconds

        state: str | Omit = OMIT
        if not isinstance(self.state, Omit):
            state = self.state.value

        target: dict[str, Any] | Omit = OMIT
        if not isinstance(self.target, Omit):
            target = self.target.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "invocation": invocation,
                "name": name,
                "schedule": schedule,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if max_lateness_seconds is not OMIT:
            field_dict["max_lateness_seconds"] = max_lateness_seconds
        if state is not OMIT:
            field_dict["state"] = state
        if target is not OMIT:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cron_schedule import CronSchedule
        from ..models.once_schedule import OnceSchedule
        from ..models.schedule_create_labels import ScheduleCreateLabels
        from ..models.schedule_invocation_input import ScheduleInvocationInput
        from ..models.schedule_target import ScheduleTarget

        d = dict(src_dict)
        invocation = ScheduleInvocationInput.from_dict(d.pop("invocation"))

        name = d.pop("name")

        def _parse_schedule(data: object) -> CronSchedule | OnceSchedule:
            from a13n._union import choose_union

            branch = choose_union(data, "e9cb1bffd1d7")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_schedule_rule_type_0 = CronSchedule.from_dict(data)

                return componentsschemas_schedule_rule_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_schedule_rule_type_1 = OnceSchedule.from_dict(data)

                return componentsschemas_schedule_rule_type_1
            raise ValueError("Value does not match its Service union branch")

        schedule = _parse_schedule(d.pop("schedule"))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: ScheduleCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = ScheduleCreateLabels.from_dict(_labels)

        max_lateness_seconds = d.pop("max_lateness_seconds", OMIT)

        _state = d.pop("state", OMIT)
        state: ScheduleCreateState | Omit
        if isinstance(_state, Omit):
            state = OMIT
        else:
            state = ScheduleCreateState(_state)

        _target = d.pop("target", OMIT)
        target: ScheduleTarget | Omit
        if isinstance(_target, Omit):
            target = OMIT
        else:
            target = ScheduleTarget.from_dict(_target)

        schedule_create = cls(
            invocation=invocation,
            name=name,
            schedule=schedule,
            description=description,
            labels=labels,
            max_lateness_seconds=max_lateness_seconds,
            state=state,
            target=target,
        )

        return schedule_create
