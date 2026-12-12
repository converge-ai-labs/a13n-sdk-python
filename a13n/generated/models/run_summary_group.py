from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.run_sample import RunSample


T = TypeVar("T", bound="RunSummaryGroup")


@_attrs_define(repr=False)
class RunSummaryGroup:
    """
    Attributes:
        agent_id (str):
        agent_name (str):
        agent_revision_id (None | str):
        samples (list[RunSample]):
        cancelled (int | Omit):
        completed (int | Omit):
        failed (int | Omit):
        retried (int | Omit):
        total (int | Omit):
    """

    agent_id: str
    agent_name: str
    agent_revision_id: str | None
    samples: list[RunSample]
    cancelled: int | Omit = OMIT
    completed: int | Omit = OMIT
    failed: int | Omit = OMIT
    retried: int | Omit = OMIT
    total: int | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        agent_name = self.agent_name

        agent_revision_id: str | None
        agent_revision_id = self.agent_revision_id

        samples = []
        for samples_item_data in self.samples:
            samples_item = samples_item_data.to_dict()
            samples.append(samples_item)

        cancelled = self.cancelled

        completed = self.completed

        failed = self.failed

        retried = self.retried

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "agent_name": agent_name,
                "agent_revision_id": agent_revision_id,
                "samples": samples,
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
        from ..models.run_sample import RunSample

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        agent_name = d.pop("agent_name")

        def _parse_agent_revision_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id"))

        samples = []
        _samples = d.pop("samples")
        for samples_item_data in _samples:
            samples_item = RunSample.from_dict(samples_item_data)

            samples.append(samples_item)

        cancelled = d.pop("cancelled", OMIT)

        completed = d.pop("completed", OMIT)

        failed = d.pop("failed", OMIT)

        retried = d.pop("retried", OMIT)

        total = d.pop("total", OMIT)

        run_summary_group = cls(
            agent_id=agent_id,
            agent_name=agent_name,
            agent_revision_id=agent_revision_id,
            samples=samples,
            cancelled=cancelled,
            completed=completed,
            failed=failed,
            retried=retried,
            total=total,
        )

        run_summary_group.additional_properties = d
        return run_summary_group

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
