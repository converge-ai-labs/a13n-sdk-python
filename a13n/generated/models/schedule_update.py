from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.cron_schedule import CronSchedule
    from ..models.once_schedule import OnceSchedule
    from ..models.schedule_invocation_input import ScheduleInvocationInput
    from ..models.schedule_target import ScheduleTarget
    from ..models.schedule_update_labels import ScheduleUpdateLabels


T = TypeVar("T", bound="ScheduleUpdate")


@_attrs_define(repr=False)
class ScheduleUpdate:
    """
    Attributes:
        description (None | str | Omit):
        invocation (ScheduleInvocationInput | Omit):
        labels (ScheduleUpdateLabels | Omit):
        max_lateness_seconds (int | Omit):
        name (str | Omit):
        schedule (CronSchedule | OnceSchedule | Omit):
        target (ScheduleTarget | Omit): Omitted IDs create a session and, for thread mode, one empty reusable thread.
    """

    description: str | Omit | None = OMIT
    invocation: ScheduleInvocationInput | Omit = OMIT
    labels: ScheduleUpdateLabels | Omit = OMIT
    max_lateness_seconds: int | Omit = OMIT
    name: str | Omit = OMIT
    schedule: CronSchedule | OnceSchedule | Omit = OMIT
    target: ScheduleTarget | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.cron_schedule import CronSchedule

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        invocation: dict[str, Any] | Omit = OMIT
        if not isinstance(self.invocation, Omit):
            invocation = self.invocation.to_dict()

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        max_lateness_seconds = self.max_lateness_seconds

        name = self.name

        schedule: dict[str, Any] | Omit
        if isinstance(self.schedule, Omit):
            schedule = OMIT
        elif isinstance(self.schedule, CronSchedule):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule.to_dict()

        target: dict[str, Any] | Omit = OMIT
        if not isinstance(self.target, Omit):
            target = self.target.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not OMIT:
            field_dict["description"] = description
        if invocation is not OMIT:
            field_dict["invocation"] = invocation
        if labels is not OMIT:
            field_dict["labels"] = labels
        if max_lateness_seconds is not OMIT:
            field_dict["max_lateness_seconds"] = max_lateness_seconds
        if name is not OMIT:
            field_dict["name"] = name
        if schedule is not OMIT:
            field_dict["schedule"] = schedule
        if target is not OMIT:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cron_schedule import CronSchedule
        from ..models.once_schedule import OnceSchedule
        from ..models.schedule_invocation_input import ScheduleInvocationInput
        from ..models.schedule_target import ScheduleTarget
        from ..models.schedule_update_labels import ScheduleUpdateLabels

        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _invocation = d.pop("invocation", OMIT)
        invocation: ScheduleInvocationInput | Omit
        if isinstance(_invocation, Omit):
            invocation = OMIT
        else:
            invocation = ScheduleInvocationInput.from_dict(_invocation)

        _labels = d.pop("labels", OMIT)
        labels: ScheduleUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = ScheduleUpdateLabels.from_dict(_labels)

        max_lateness_seconds = d.pop("max_lateness_seconds", OMIT)

        name = d.pop("name", OMIT)

        def _parse_schedule(data: object) -> CronSchedule | OnceSchedule | Omit:
            if isinstance(data, Omit):
                return data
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

        schedule = _parse_schedule(d.pop("schedule", OMIT))

        _target = d.pop("target", OMIT)
        target: ScheduleTarget | Omit
        if isinstance(_target, Omit):
            target = OMIT
        else:
            target = ScheduleTarget.from_dict(_target)

        schedule_update = cls(
            description=description,
            invocation=invocation,
            labels=labels,
            max_lateness_seconds=max_lateness_seconds,
            name=name,
            schedule=schedule,
            target=target,
        )

        return schedule_update
