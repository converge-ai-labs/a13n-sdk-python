from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        name (None | str | Omit):
        target (EventThreadTarget | ExistingThreadTarget | None | StoreOnly | Omit):
    """

    name: str | Omit | None = OMIT
    target: EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_thread_target import EventThreadTarget
        from ..models.existing_thread_target import ExistingThreadTarget
        from ..models.store_only import StoreOnly

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        target: dict[str, Any] | Omit | None
        if isinstance(self.target, Omit):
            target = OMIT
        elif isinstance(self.target, StoreOnly):
            target = self.target.to_dict()
        elif isinstance(self.target, EventThreadTarget):
            target = self.target.to_dict()
        elif isinstance(self.target, ExistingThreadTarget):
            target = self.target.to_dict()
        else:
            target = self.target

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

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_target(data: object) -> EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_type_0 = StoreOnly.from_dict(data)

                return componentsschemas_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_type_1 = EventThreadTarget.from_dict(data)

                return componentsschemas_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_type_2 = ExistingThreadTarget.from_dict(data)

                return componentsschemas_target_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EventThreadTarget | ExistingThreadTarget | StoreOnly | Omit | None, data)

        target = _parse_target(d.pop("target", OMIT))

        trigger_update = cls(
            name=name,
            target=target,
        )

        return trigger_update
