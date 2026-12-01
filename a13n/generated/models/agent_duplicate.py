from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.agent_duplicate_labels import AgentDuplicateLabels


T = TypeVar("T", bound="AgentDuplicate")


@_attrs_define(repr=False)
class AgentDuplicate:
    """A new head whose first revision copies `revision_id`, by default the source's default revision.

    Attributes:
        name (str):
        description (str | Omit):
        labels (AgentDuplicateLabels | Omit):
        revision_id (None | str | Omit):
    """

    name: str
    description: str | Omit = OMIT
    labels: AgentDuplicateLabels | Omit = OMIT
    revision_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        revision_id: str | Omit | None
        if isinstance(self.revision_id, Omit):
            revision_id = OMIT
        else:
            revision_id = self.revision_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if revision_id is not OMIT:
            field_dict["revision_id"] = revision_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_duplicate_labels import AgentDuplicateLabels

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", OMIT)

        _labels = d.pop("labels", OMIT)
        labels: AgentDuplicateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = AgentDuplicateLabels.from_dict(_labels)

        def _parse_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        revision_id = _parse_revision_id(d.pop("revision_id", OMIT))

        agent_duplicate = cls(
            name=name,
            description=description,
            labels=labels,
            revision_id=revision_id,
        )

        return agent_duplicate
