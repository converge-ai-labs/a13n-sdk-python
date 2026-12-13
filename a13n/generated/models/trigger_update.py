from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.event_thread_target import EventThreadTarget
    from ..models.existing_thread_target import ExistingThreadTarget
    from ..models.store_only import StoreOnly


T = TypeVar("T", bound="TriggerUpdate")


@_attrs_define(repr=False)
class TriggerUpdate:
    """
    Attributes:
        name (str | Omit):
        target (EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit):
    """

    name: str | Omit = OMIT
    target: EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_thread_target import EventThreadTarget
        from ..models.store_only import StoreOnly

        name = self.name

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

        field_dict.update({})
        if name is not OMIT:
            field_dict["name"] = name
        if target is not OMIT:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_thread_target import EventThreadTarget
        from ..models.existing_thread_target import ExistingThreadTarget
        from ..models.store_only import StoreOnly

        d = dict(src_dict)
        name = d.pop("name", OMIT)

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

        trigger_update = cls(
            name=name,
            target=target,
        )

        return trigger_update
