from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.template_config import TemplateConfig
    from ..models.template_update_labels import TemplateUpdateLabels


T = TypeVar("T", bound="TemplateUpdate")


@_attrs_define(repr=False)
class TemplateUpdate:
    """Fields left out stay unchanged; `description: null` clears it.

    A new provider or recipe needs `write` on the provider and applies to environments created afterwards;
    existing ones keep their accepted recipe. Idle timers apply live to instances that inherit them. `enabled: false`
    refuses new environments, including reserved ones never created; created ones keep working.

        Attributes:
            config (TemplateConfig | Omit):
            description (None | str | Omit):
            enabled (bool | Omit):
            labels (TemplateUpdateLabels | Omit):
            name (str | Omit):
            provider_id (str | Omit):
    """

    config: TemplateConfig | Omit = OMIT
    description: str | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    labels: TemplateUpdateLabels | Omit = OMIT
    name: str | Omit = OMIT
    provider_id: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        enabled = self.enabled

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        name = self.name

        provider_id = self.provider_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name
        if provider_id is not OMIT:
            field_dict["provider_id"] = provider_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.template_config import TemplateConfig
        from ..models.template_update_labels import TemplateUpdateLabels

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: TemplateConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = TemplateConfig.from_dict(_config)

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        enabled = d.pop("enabled", OMIT)

        _labels = d.pop("labels", OMIT)
        labels: TemplateUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = TemplateUpdateLabels.from_dict(_labels)

        name = d.pop("name", OMIT)

        provider_id = d.pop("provider_id", OMIT)

        template_update = cls(
            config=config,
            description=description,
            enabled=enabled,
            labels=labels,
            name=name,
            provider_id=provider_id,
        )

        return template_update
