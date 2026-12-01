from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.template_config import TemplateConfig
    from ..models.template_create_labels import TemplateCreateLabels


T = TypeVar("T", bound="TemplateCreate")


@_attrs_define(repr=False)
class TemplateCreate:
    """
    Attributes:
        name (str):
        provider_id (str):
        config (TemplateConfig | Omit):
        description (None | str | Omit):
        labels (TemplateCreateLabels | Omit):
    """

    name: str
    provider_id: str
    config: TemplateConfig | Omit = OMIT
    description: str | Omit | None = OMIT
    labels: TemplateCreateLabels | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider_id = self.provider_id

        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "provider_id": provider_id,
            }
        )
        if config is not OMIT:
            field_dict["config"] = config
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.template_config import TemplateConfig
        from ..models.template_create_labels import TemplateCreateLabels

        d = dict(src_dict)
        name = d.pop("name")

        provider_id = d.pop("provider_id")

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

        _labels = d.pop("labels", OMIT)
        labels: TemplateCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = TemplateCreateLabels.from_dict(_labels)

        template_create = cls(
            name=name,
            provider_id=provider_id,
            config=config,
            description=description,
            labels=labels,
        )

        return template_create
