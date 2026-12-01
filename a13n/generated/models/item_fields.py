from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.item_kind import ItemKind
from ..models.item_state import ItemState
from ..types import OMIT, Omit

T = TypeVar("T", bound="ItemFields")


@_attrs_define(repr=False)
class ItemFields:
    """
    Attributes:
        ended_at (datetime.datetime | None | Omit):
        kind (ItemKind | Omit):
        last_stream_id (str | Omit):
        state (ItemState | Omit):
    """

    ended_at: datetime.datetime | Omit | None = OMIT
    kind: ItemKind | Omit = OMIT
    last_stream_id: str | Omit = OMIT
    state: ItemState | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ended_at: str | Omit | None
        if isinstance(self.ended_at, Omit):
            ended_at = OMIT
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        kind: str | Omit = OMIT
        if not isinstance(self.kind, Omit):
            kind = self.kind.value

        last_stream_id = self.last_stream_id

        state: str | Omit = OMIT
        if not isinstance(self.state, Omit):
            state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ended_at is not OMIT:
            field_dict["ended_at"] = ended_at
        if kind is not OMIT:
            field_dict["kind"] = kind
        if last_stream_id is not OMIT:
            field_dict["last_stream_id"] = last_stream_id
        if state is not OMIT:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ended_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | Omit | None, data)

        ended_at = _parse_ended_at(d.pop("ended_at", OMIT))

        _kind = d.pop("kind", OMIT)
        kind: ItemKind | Omit
        if isinstance(_kind, Omit):
            kind = OMIT
        else:
            kind = ItemKind(_kind)

        last_stream_id = d.pop("last_stream_id", OMIT)

        _state = d.pop("state", OMIT)
        state: ItemState | Omit
        if isinstance(_state, Omit):
            state = OMIT
        else:
            state = ItemState(_state)

        item_fields = cls(
            ended_at=ended_at,
            kind=kind,
            last_stream_id=last_stream_id,
            state=state,
        )

        item_fields.additional_properties = d
        return item_fields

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
