from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.event_thread_target import EventThreadTarget
    from ..models.existing_thread_target import ExistingThreadTarget
    from ..models.store_only import StoreOnly
    from ..models.trigger_create_parameters import TriggerCreateParameters


T = TypeVar("T", bound="TriggerCreate")


@_attrs_define(repr=False)
class TriggerCreate:
    """
    Attributes:
        connection_id (str):
        event_type (str):
        name (str):
        parameters (TriggerCreateParameters | Omit):
        target (EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit):
    """

    connection_id: str
    event_type: str
    name: str
    parameters: TriggerCreateParameters | Omit = OMIT
    target: EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_thread_target import EventThreadTarget
        from ..models.store_only import StoreOnly

        connection_id = self.connection_id

        event_type = self.event_type

        name = self.name

        parameters: dict[str, Any] | Omit = OMIT
        if not isinstance(self.parameters, Omit):
            parameters = self.parameters.to_dict()

        target: dict[str, Any] | Omit
        if isinstance(self.target, Omit):
            target = OMIT
        elif isinstance(self.target, StoreOnly):
            target = self.target.to_dict()
        elif isinstance(self.target, EventThreadTarget):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "event_type": event_type,
                "name": name,
            }
        )
        if parameters is not OMIT:
            field_dict["parameters"] = parameters
        if target is not OMIT:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_thread_target import EventThreadTarget
        from ..models.existing_thread_target import ExistingThreadTarget
        from ..models.store_only import StoreOnly
        from ..models.trigger_create_parameters import TriggerCreateParameters

        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        event_type = d.pop("event_type")

        name = d.pop("name")

        _parameters = d.pop("parameters", OMIT)
        parameters: TriggerCreateParameters | Omit
        if isinstance(_parameters, Omit):
            parameters = OMIT
        else:
            parameters = TriggerCreateParameters.from_dict(_parameters)

        def _parse_target(data: object) -> EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "fe2574e912c9")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_target_type_0 = StoreOnly.from_dict(data)

                return componentsschemas_target_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_target_type_1 = EventThreadTarget.from_dict(data)

                return componentsschemas_target_type_1
            if branch == 2:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_target_type_2 = ExistingThreadTarget.from_dict(data)

                return componentsschemas_target_type_2
            raise ValueError("Value does not match its Service union branch")

        target = _parse_target(d.pop("target", OMIT))

        trigger_create = cls(
            connection_id=connection_id,
            event_type=event_type,
            name=name,
            parameters=parameters,
            target=target,
        )

        return trigger_create
