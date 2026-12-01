from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.agent_config_input import AgentConfigInput
    from ..models.agent_create_labels import AgentCreateLabels


T = TypeVar("T", bound="AgentCreate")


@_attrs_define(repr=False)
class AgentCreate:
    """
    Attributes:
        config (AgentConfigInput):
        name (str):
        description (str | Omit):
        labels (AgentCreateLabels | Omit):
    """

    config: AgentConfigInput
    name: str
    description: str | Omit = OMIT
    labels: AgentCreateLabels | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        name = self.name

        description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "config": config,
                "name": name,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_input import AgentConfigInput
        from ..models.agent_create_labels import AgentCreateLabels

        d = dict(src_dict)
        config = AgentConfigInput.from_dict(d.pop("config"))

        name = d.pop("name")

        description = d.pop("description", OMIT)

        _labels = d.pop("labels", OMIT)
        labels: AgentCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = AgentCreateLabels.from_dict(_labels)

        agent_create = cls(
            config=config,
            name=name,
            description=description,
            labels=labels,
        )

        return agent_create
