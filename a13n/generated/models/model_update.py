from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.catalog_ref import CatalogRef
    from ..models.model_config_input import ModelConfigInput
    from ..models.model_pricing_entry_input import ModelPricingEntryInput


T = TypeVar("T", bound="ModelUpdate")


@_attrs_define(repr=False)
class ModelUpdate:
    """
    Attributes:
        catalog_ref (CatalogRef | None | Omit):
        config (ModelConfigInput | None | Omit):
        description (None | str | Omit):
        enabled (bool | None | Omit):
        name (None | str | Omit):
        pricing (ModelPricingEntryInput | None | Omit):
    """

    catalog_ref: CatalogRef | Omit | None = OMIT
    config: ModelConfigInput | Omit | None = OMIT
    description: str | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    name: str | Omit | None = OMIT
    pricing: ModelPricingEntryInput | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.catalog_ref import CatalogRef
        from ..models.model_config_input import ModelConfigInput
        from ..models.model_pricing_entry_input import ModelPricingEntryInput

        catalog_ref: dict[str, Any] | Omit | None
        if isinstance(self.catalog_ref, Omit):
            catalog_ref = OMIT
        elif isinstance(self.catalog_ref, CatalogRef):
            catalog_ref = self.catalog_ref.to_dict()
        else:
            catalog_ref = self.catalog_ref

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, ModelConfigInput):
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

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        pricing: dict[str, Any] | Omit | None
        if isinstance(self.pricing, Omit):
            pricing = OMIT
        elif isinstance(self.pricing, ModelPricingEntryInput):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if catalog_ref is not OMIT:
            field_dict["catalog_ref"] = catalog_ref
        if config is not OMIT:
            field_dict["config"] = config
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if name is not OMIT:
            field_dict["name"] = name
        if pricing is not OMIT:
            field_dict["pricing"] = pricing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.catalog_ref import CatalogRef
        from ..models.model_config_input import ModelConfigInput
        from ..models.model_pricing_entry_input import ModelPricingEntryInput

        d = dict(src_dict)

        def _parse_catalog_ref(data: object) -> CatalogRef | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                catalog_ref_type_0 = CatalogRef.from_dict(data)

                return catalog_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CatalogRef | Omit | None, data)

        catalog_ref = _parse_catalog_ref(d.pop("catalog_ref", OMIT))

        def _parse_config(data: object) -> ModelConfigInput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = ModelConfigInput.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelConfigInput | Omit | None, data)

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

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_pricing(data: object) -> ModelPricingEntryInput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_type_0 = ModelPricingEntryInput.from_dict(data)

                return pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelPricingEntryInput | Omit | None, data)

        pricing = _parse_pricing(d.pop("pricing", OMIT))

        model_update = cls(
            catalog_ref=catalog_ref,
            config=config,
            description=description,
            enabled=enabled,
            name=name,
            pricing=pricing,
        )

        return model_update
