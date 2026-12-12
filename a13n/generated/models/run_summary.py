from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.run_summary_group import RunSummaryGroup


T = TypeVar("T", bound="RunSummary")


@_attrs_define(repr=False)
class RunSummary:
    """
    Attributes:
        groups (list[RunSummaryGroup]):
        omitted_groups (int):
        cancelled (int | Omit):
        completed (int | Omit):
        failed (int | Omit):
        retried (int | Omit):
        total (int | Omit):
    """

    groups: list[RunSummaryGroup]
    omitted_groups: int
    cancelled: int | Omit = OMIT
    completed: int | Omit = OMIT
    failed: int | Omit = OMIT
    retried: int | Omit = OMIT
    total: int | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        omitted_groups = self.omitted_groups

        cancelled = self.cancelled

        completed = self.completed

        failed = self.failed

        retried = self.retried

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groups": groups,
                "omitted_groups": omitted_groups,
            }
        )
        if cancelled is not OMIT:
            field_dict["cancelled"] = cancelled
        if completed is not OMIT:
            field_dict["completed"] = completed
        if failed is not OMIT:
            field_dict["failed"] = failed
        if retried is not OMIT:
            field_dict["retried"] = retried
        if total is not OMIT:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_summary_group import RunSummaryGroup

        d = dict(src_dict)
        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = RunSummaryGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        omitted_groups = d.pop("omitted_groups")

        cancelled = d.pop("cancelled", OMIT)

        completed = d.pop("completed", OMIT)

        failed = d.pop("failed", OMIT)

        retried = d.pop("retried", OMIT)

        total = d.pop("total", OMIT)

        run_summary = cls(
            groups=groups,
            omitted_groups=omitted_groups,
            cancelled=cancelled,
            completed=completed,
            failed=failed,
            retried=retried,
            total=total,
        )

        run_summary.additional_properties = d
        return run_summary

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
