from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.session_create_labels import SessionCreateLabels
    from ..models.session_memory_settings import SessionMemorySettings
    from ..models.session_origin import SessionOrigin


T = TypeVar("T", bound="SessionCreate")


@_attrs_define(repr=False)
class SessionCreate:
    """
    Attributes:
        auto_recreate_lost_environment (bool | Omit):
        labels (SessionCreateLabels | Omit):
        memory (None | SessionMemorySettings | Omit):
        origin (None | SessionOrigin | Omit):
        title (None | str | Omit):
    """

    auto_recreate_lost_environment: bool | Omit = OMIT
    labels: SessionCreateLabels | Omit = OMIT
    memory: SessionMemorySettings | Omit | None = OMIT
    origin: SessionOrigin | Omit | None = OMIT
    title: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.session_origin import SessionOrigin

        auto_recreate_lost_environment = self.auto_recreate_lost_environment

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        memory: dict[str, Any] | Omit | None
        if isinstance(self.memory, Omit):
            memory = OMIT
        elif isinstance(self.memory, SessionMemorySettings):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        origin: dict[str, Any] | Omit | None
        if isinstance(self.origin, Omit):
            origin = OMIT
        elif isinstance(self.origin, SessionOrigin):
            origin = self.origin.to_dict()
        else:
            origin = self.origin

        title: str | Omit | None
        if isinstance(self.title, Omit):
            title = OMIT
        else:
            title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if auto_recreate_lost_environment is not OMIT:
            field_dict["auto_recreate_lost_environment"] = auto_recreate_lost_environment
        if labels is not OMIT:
            field_dict["labels"] = labels
        if memory is not OMIT:
            field_dict["memory"] = memory
        if origin is not OMIT:
            field_dict["origin"] = origin
        if title is not OMIT:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_create_labels import SessionCreateLabels
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.session_origin import SessionOrigin

        d = dict(src_dict)
        auto_recreate_lost_environment = d.pop("auto_recreate_lost_environment", OMIT)

        _labels = d.pop("labels", OMIT)
        labels: SessionCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = SessionCreateLabels.from_dict(_labels)

        def _parse_memory(data: object) -> SessionMemorySettings | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                memory_type_0 = SessionMemorySettings.from_dict(data)

                return memory_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionMemorySettings | Omit | None, data)

        memory = _parse_memory(d.pop("memory", OMIT))

        def _parse_origin(data: object) -> SessionOrigin | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                origin_type_0 = SessionOrigin.from_dict(data)

                return origin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionOrigin | Omit | None, data)

        origin = _parse_origin(d.pop("origin", OMIT))

        def _parse_title(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        title = _parse_title(d.pop("title", OMIT))

        session_create = cls(
            auto_recreate_lost_environment=auto_recreate_lost_environment,
            labels=labels,
            memory=memory,
            origin=origin,
            title=title,
        )

        return session_create
