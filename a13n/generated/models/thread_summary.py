from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="ThreadSummary")


@_attrs_define(repr=False)
class ThreadSummary:
    """
    Attributes:
        created_at (datetime.datetime):
        id (str):
        session_id (str):
        workspace_id (str):
        view (Literal['compact'] | Omit):
    """

    created_at: datetime.datetime
    id: str
    session_id: str
    workspace_id: str
    view: Literal["compact"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = self.id

        session_id = self.session_id

        workspace_id = self.workspace_id

        view = self.view

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "session_id": session_id,
                "workspace_id": workspace_id,
            }
        )
        if view is not OMIT:
            field_dict["view"] = view

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        session_id = d.pop("session_id")

        workspace_id = d.pop("workspace_id")

        view = d.pop("view", OMIT)
        if not isinstance(view, Omit) and (view != "compact" or type(view) is not str):
            raise ValueError("view does not match its Service const")
        view = cast(Literal["compact"] | Omit, view)

        thread_summary = cls(
            created_at=created_at,
            id=id,
            session_id=session_id,
            workspace_id=workspace_id,
            view=view,
        )

        thread_summary.additional_properties = d
        return thread_summary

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
