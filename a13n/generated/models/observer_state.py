from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.observer_state_children import ObserverStateChildren
    from ..models.observer_state_parts import ObserverStateParts
    from ..models.observer_state_text_message_ids import ObserverStateTextMessageIds
    from ..models.observer_state_threads import ObserverStateThreads


T = TypeVar("T", bound="ObserverState")


@_attrs_define(repr=False)
class ObserverState:
    """
    Attributes:
        children (ObserverStateChildren | Omit):
        parts (ObserverStateParts | Omit):
        parts_request_index (int | None | Omit):
        request_index (int | Omit):
        text_message_ids (ObserverStateTextMessageIds | Omit):
        threads (ObserverStateThreads | Omit):
    """

    children: ObserverStateChildren | Omit = OMIT
    parts: ObserverStateParts | Omit = OMIT
    parts_request_index: int | Omit | None = OMIT
    request_index: int | Omit = OMIT
    text_message_ids: ObserverStateTextMessageIds | Omit = OMIT
    threads: ObserverStateThreads | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        children: dict[str, Any] | Omit = OMIT
        if not isinstance(self.children, Omit):
            children = self.children.to_dict()

        parts: dict[str, Any] | Omit = OMIT
        if not isinstance(self.parts, Omit):
            parts = self.parts.to_dict()

        parts_request_index: int | Omit | None
        if isinstance(self.parts_request_index, Omit):
            parts_request_index = OMIT
        else:
            parts_request_index = self.parts_request_index

        request_index = self.request_index

        text_message_ids: dict[str, Any] | Omit = OMIT
        if not isinstance(self.text_message_ids, Omit):
            text_message_ids = self.text_message_ids.to_dict()

        threads: dict[str, Any] | Omit = OMIT
        if not isinstance(self.threads, Omit):
            threads = self.threads.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if children is not OMIT:
            field_dict["children"] = children
        if parts is not OMIT:
            field_dict["parts"] = parts
        if parts_request_index is not OMIT:
            field_dict["parts_request_index"] = parts_request_index
        if request_index is not OMIT:
            field_dict["request_index"] = request_index
        if text_message_ids is not OMIT:
            field_dict["text_message_ids"] = text_message_ids
        if threads is not OMIT:
            field_dict["threads"] = threads

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.observer_state_children import ObserverStateChildren
        from ..models.observer_state_parts import ObserverStateParts
        from ..models.observer_state_text_message_ids import ObserverStateTextMessageIds
        from ..models.observer_state_threads import ObserverStateThreads

        d = dict(src_dict)
        _children = d.pop("children", OMIT)
        children: ObserverStateChildren | Omit
        if isinstance(_children, Omit):
            children = OMIT
        else:
            children = ObserverStateChildren.from_dict(_children)

        _parts = d.pop("parts", OMIT)
        parts: ObserverStateParts | Omit
        if isinstance(_parts, Omit):
            parts = OMIT
        else:
            parts = ObserverStateParts.from_dict(_parts)

        def _parse_parts_request_index(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        parts_request_index = _parse_parts_request_index(d.pop("parts_request_index", OMIT))

        request_index = d.pop("request_index", OMIT)

        _text_message_ids = d.pop("text_message_ids", OMIT)
        text_message_ids: ObserverStateTextMessageIds | Omit
        if isinstance(_text_message_ids, Omit):
            text_message_ids = OMIT
        else:
            text_message_ids = ObserverStateTextMessageIds.from_dict(_text_message_ids)

        _threads = d.pop("threads", OMIT)
        threads: ObserverStateThreads | Omit
        if isinstance(_threads, Omit):
            threads = OMIT
        else:
            threads = ObserverStateThreads.from_dict(_threads)

        observer_state = cls(
            children=children,
            parts=parts,
            parts_request_index=parts_request_index,
            request_index=request_index,
            text_message_ids=text_message_ids,
            threads=threads,
        )

        observer_state.additional_properties = d
        return observer_state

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
