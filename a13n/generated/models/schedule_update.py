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
    from ..models.schedule_update_labels_type_0 import ScheduleUpdateLabelsType0


T = TypeVar("T", bound="ScheduleUpdate")


@_attrs_define(repr=False)
class ScheduleUpdate:
    """
    Attributes:
        description (None | str | Omit):
        invocation (None | ScheduleInvocationInput | Omit):
        labels (None | ScheduleUpdateLabelsType0 | Omit):
        max_lateness_seconds (int | None | Omit):
        name (None | str | Omit):
        schedule (CronSchedule | None | OnceSchedule | Omit):
        target (None | ScheduleTarget | Omit):
    """

    description: str | Omit | None = OMIT
    invocation: ScheduleInvocationInput | Omit | None = OMIT
    labels: ScheduleUpdateLabelsType0 | Omit | None = OMIT
    max_lateness_seconds: int | Omit | None = OMIT
    name: str | Omit | None = OMIT
    schedule: CronSchedule | OnceSchedule | Omit | None = OMIT
    target: ScheduleTarget | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.cron_schedule import CronSchedule
        from ..models.once_schedule import OnceSchedule
        from ..models.schedule_invocation_input import ScheduleInvocationInput
        from ..models.schedule_target import ScheduleTarget
        from ..models.schedule_update_labels_type_0 import ScheduleUpdateLabelsType0

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        invocation: dict[str, Any] | Omit | None
        if isinstance(self.invocation, Omit):
            invocation = OMIT
        elif isinstance(self.invocation, ScheduleInvocationInput):
            invocation = self.invocation.to_dict()
        else:
            invocation = self.invocation

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, ScheduleUpdateLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        max_lateness_seconds: int | Omit | None
        if isinstance(self.max_lateness_seconds, Omit):
            max_lateness_seconds = OMIT
        else:
            max_lateness_seconds = self.max_lateness_seconds

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        schedule: dict[str, Any] | Omit | None
        if isinstance(self.schedule, Omit):
            schedule = OMIT
        elif isinstance(self.schedule, CronSchedule):
            schedule = self.schedule.to_dict()
        elif isinstance(self.schedule, OnceSchedule):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule

        target: dict[str, Any] | Omit | None
        if isinstance(self.target, Omit):
            target = OMIT
        elif isinstance(self.target, ScheduleTarget):
            target = self.target.to_dict()
        else:
            target = self.target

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
        from ..models.schedule_update_labels_type_0 import ScheduleUpdateLabelsType0

        d = dict(src_dict)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        def _parse_invocation(data: object) -> ScheduleInvocationInput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invocation_type_0 = ScheduleInvocationInput.from_dict(data)

                return invocation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ScheduleInvocationInput | Omit | None, data)

        invocation = _parse_invocation(d.pop("invocation", OMIT))

        def _parse_labels(data: object) -> ScheduleUpdateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = ScheduleUpdateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ScheduleUpdateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_max_lateness_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        max_lateness_seconds = _parse_max_lateness_seconds(d.pop("max_lateness_seconds", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_schedule(data: object) -> CronSchedule | OnceSchedule | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schedule_rule_type_0 = CronSchedule.from_dict(data)

                return componentsschemas_schedule_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schedule_rule_type_1 = OnceSchedule.from_dict(data)

                return componentsschemas_schedule_rule_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CronSchedule | OnceSchedule | Omit | None, data)

        schedule = _parse_schedule(d.pop("schedule", OMIT))

        def _parse_target(data: object) -> ScheduleTarget | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_type_0 = ScheduleTarget.from_dict(data)

                return target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ScheduleTarget | Omit | None, data)

        target = _parse_target(d.pop("target", OMIT))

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
