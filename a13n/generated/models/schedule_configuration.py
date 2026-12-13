from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.schedule_state import ScheduleState

if TYPE_CHECKING:
    from ..models.cron_schedule import CronSchedule
    from ..models.once_schedule import OnceSchedule


T = TypeVar("T", bound="ScheduleConfiguration")


@_attrs_define(repr=False)
class ScheduleConfiguration:
    """
    Attributes:
        id (str):
        max_lateness_seconds (int):
        name (str):
        pause_reason (None | str):
        principal_id (str):
        schedule (CronSchedule | OnceSchedule):
        session_id (str):
        state (ScheduleState):
        version (int):
    """

    id: str
    max_lateness_seconds: int
    name: str
    pause_reason: str | None
    principal_id: str
    schedule: CronSchedule | OnceSchedule
    session_id: str
    state: ScheduleState
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cron_schedule import CronSchedule

        id = self.id

        max_lateness_seconds = self.max_lateness_seconds

        name = self.name

        pause_reason: str | None
        pause_reason = self.pause_reason

        principal_id = self.principal_id

        schedule: dict[str, Any]
        if isinstance(self.schedule, CronSchedule):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule.to_dict()

        session_id = self.session_id

        state = self.state.value

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "max_lateness_seconds": max_lateness_seconds,
                "name": name,
                "pause_reason": pause_reason,
                "principal_id": principal_id,
                "schedule": schedule,
                "session_id": session_id,
                "state": state,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cron_schedule import CronSchedule
        from ..models.once_schedule import OnceSchedule

        d = dict(src_dict)
        id = d.pop("id")

        max_lateness_seconds = d.pop("max_lateness_seconds")

        name = d.pop("name")

        def _parse_pause_reason(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        pause_reason = _parse_pause_reason(d.pop("pause_reason"))

        principal_id = d.pop("principal_id")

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

        session_id = d.pop("session_id")

        state = ScheduleState(d.pop("state"))

        version = d.pop("version")

        schedule_configuration = cls(
            id=id,
            max_lateness_seconds=max_lateness_seconds,
            name=name,
            pause_reason=pause_reason,
            principal_id=principal_id,
            schedule=schedule,
            session_id=session_id,
            state=state,
            version=version,
        )

        schedule_configuration.additional_properties = d
        return schedule_configuration

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
