from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.arguments import Arguments
    from ..models.display_continuation_memory_sources import DisplayContinuationMemorySources
    from ..models.display_continuation_open_request_items import DisplayContinuationOpenRequestItems
    from ..models.display_continuation_response_groups import DisplayContinuationResponseGroups
    from ..models.fragment_state import FragmentState
    from ..models.observer_continuation import ObserverContinuation
    from ..models.stream_position import StreamPosition


T = TypeVar("T", bound="DisplayContinuation")


@_attrs_define(repr=False)
class DisplayContinuation:
    """Parsing state at a semantic cut; Host paging may retire only immutable items.

    Attributes:
        next_ordinal (int):
        position (StreamPosition):
        run_id (str):
        arguments (Arguments | None | Omit):
        fragments (FragmentState | Omit): Incomplete custom payloads, not a journal of completed events.
        full_content (bool | Omit):
        memory_sources (DisplayContinuationMemorySources | Omit):
        observer (ObserverContinuation | Omit): Native conversion cursors required to resume mid-part, without raw
            history.
        open_request_items (DisplayContinuationOpenRequestItems | Omit):
        response_groups (DisplayContinuationResponseGroups | Omit):
    """

    next_ordinal: int
    position: StreamPosition
    run_id: str
    arguments: Arguments | Omit | None = OMIT
    fragments: FragmentState | Omit = OMIT
    full_content: bool | Omit = OMIT
    memory_sources: DisplayContinuationMemorySources | Omit = OMIT
    observer: ObserverContinuation | Omit = OMIT
    open_request_items: DisplayContinuationOpenRequestItems | Omit = OMIT
    response_groups: DisplayContinuationResponseGroups | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.arguments import Arguments

        next_ordinal = self.next_ordinal

        position = self.position.to_dict()

        run_id = self.run_id

        arguments: dict[str, Any] | Omit | None
        if isinstance(self.arguments, Omit):
            arguments = OMIT
        elif isinstance(self.arguments, Arguments):
            arguments = self.arguments.to_dict()
        else:
            arguments = self.arguments

        fragments: dict[str, Any] | Omit = OMIT
        if not isinstance(self.fragments, Omit):
            fragments = self.fragments.to_dict()

        full_content = self.full_content

        memory_sources: dict[str, Any] | Omit = OMIT
        if not isinstance(self.memory_sources, Omit):
            memory_sources = self.memory_sources.to_dict()

        observer: dict[str, Any] | Omit = OMIT
        if not isinstance(self.observer, Omit):
            observer = self.observer.to_dict()

        open_request_items: dict[str, Any] | Omit = OMIT
        if not isinstance(self.open_request_items, Omit):
            open_request_items = self.open_request_items.to_dict()

        response_groups: dict[str, Any] | Omit = OMIT
        if not isinstance(self.response_groups, Omit):
            response_groups = self.response_groups.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "next_ordinal": next_ordinal,
                "position": position,
                "run_id": run_id,
            }
        )
        if arguments is not OMIT:
            field_dict["arguments"] = arguments
        if fragments is not OMIT:
            field_dict["fragments"] = fragments
        if full_content is not OMIT:
            field_dict["full_content"] = full_content
        if memory_sources is not OMIT:
            field_dict["memory_sources"] = memory_sources
        if observer is not OMIT:
            field_dict["observer"] = observer
        if open_request_items is not OMIT:
            field_dict["open_request_items"] = open_request_items
        if response_groups is not OMIT:
            field_dict["response_groups"] = response_groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.arguments import Arguments
        from ..models.display_continuation_memory_sources import DisplayContinuationMemorySources
        from ..models.display_continuation_open_request_items import (
            DisplayContinuationOpenRequestItems,
        )
        from ..models.display_continuation_response_groups import DisplayContinuationResponseGroups
        from ..models.fragment_state import FragmentState
        from ..models.observer_continuation import ObserverContinuation
        from ..models.stream_position import StreamPosition

        d = dict(src_dict)
        next_ordinal = d.pop("next_ordinal")

        position = StreamPosition.from_dict(d.pop("position"))

        run_id = d.pop("run_id")

        def _parse_arguments(data: object) -> Arguments | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                arguments_type_0 = Arguments.from_dict(data)

                return arguments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Arguments | Omit | None, data)

        arguments = _parse_arguments(d.pop("arguments", OMIT))

        _fragments = d.pop("fragments", OMIT)
        fragments: FragmentState | Omit
        if isinstance(_fragments, Omit):
            fragments = OMIT
        else:
            fragments = FragmentState.from_dict(_fragments)

        full_content = d.pop("full_content", OMIT)

        _memory_sources = d.pop("memory_sources", OMIT)
        memory_sources: DisplayContinuationMemorySources | Omit
        if isinstance(_memory_sources, Omit):
            memory_sources = OMIT
        else:
            memory_sources = DisplayContinuationMemorySources.from_dict(_memory_sources)

        _observer = d.pop("observer", OMIT)
        observer: ObserverContinuation | Omit
        if isinstance(_observer, Omit):
            observer = OMIT
        else:
            observer = ObserverContinuation.from_dict(_observer)

        _open_request_items = d.pop("open_request_items", OMIT)
        open_request_items: DisplayContinuationOpenRequestItems | Omit
        if isinstance(_open_request_items, Omit):
            open_request_items = OMIT
        else:
            open_request_items = DisplayContinuationOpenRequestItems.from_dict(_open_request_items)

        _response_groups = d.pop("response_groups", OMIT)
        response_groups: DisplayContinuationResponseGroups | Omit
        if isinstance(_response_groups, Omit):
            response_groups = OMIT
        else:
            response_groups = DisplayContinuationResponseGroups.from_dict(_response_groups)

        display_continuation = cls(
            next_ordinal=next_ordinal,
            position=position,
            run_id=run_id,
            arguments=arguments,
            fragments=fragments,
            full_content=full_content,
            memory_sources=memory_sources,
            observer=observer,
            open_request_items=open_request_items,
            response_groups=response_groups,
        )

        return display_continuation
