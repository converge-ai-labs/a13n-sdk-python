from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.template_config import TemplateConfig
    from ..models.template_update_labels_type_0 import TemplateUpdateLabelsType0


T = TypeVar("T", bound="TemplateUpdate")


@_attrs_define(repr=False)
class TemplateUpdate:
    """Fields left out stay unchanged; `description: null` clears it.

    A new provider or recipe needs `write` on the provider and applies to environments created afterwards;
    existing ones keep their accepted recipe. Idle timers apply live to instances that inherit them. `enabled: false`
    refuses new environments, including reserved ones never created; created ones keep working.

        Attributes:
            config (None | TemplateConfig | Omit):
            description (None | str | Omit):
            enabled (bool | None | Omit):
            labels (None | TemplateUpdateLabelsType0 | Omit):
            name (None | str | Omit):
            provider_id (None | str | Omit):
    """

    config: TemplateConfig | Omit | None = OMIT
    description: str | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    labels: TemplateUpdateLabelsType0 | Omit | None = OMIT
    name: str | Omit | None = OMIT
    provider_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.template_config import TemplateConfig
        from ..models.template_update_labels_type_0 import TemplateUpdateLabelsType0

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, TemplateConfig):
            config = self.config.to_dict()
        else:
            config = self.config

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        labels: dict[str, Any] | Omit | None
        if isinstance(self.labels, Omit):
            labels = OMIT
        elif isinstance(self.labels, TemplateUpdateLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        provider_id: str | Omit | None
        if isinstance(self.provider_id, Omit):
            provider_id = OMIT
        else:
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
        from ..models.template_update_labels_type_0 import TemplateUpdateLabelsType0

        d = dict(src_dict)

        def _parse_config(data: object) -> TemplateConfig | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = TemplateConfig.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(TemplateConfig | Omit | None, data)

        config = _parse_config(d.pop("config", OMIT))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        def _parse_labels(data: object) -> TemplateUpdateLabelsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = TemplateUpdateLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(TemplateUpdateLabelsType0 | Omit | None, data)

        labels = _parse_labels(d.pop("labels", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_provider_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        provider_id = _parse_provider_id(d.pop("provider_id", OMIT))

        template_update = cls(
            config=config,
            description=description,
            enabled=enabled,
            labels=labels,
            name=name,
            provider_id=provider_id,
        )

        return template_update
