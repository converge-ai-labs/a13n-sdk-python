from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.pricing_mode import PricingMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.catalog_ref import CatalogRef
    from ..models.model_config_input import ModelConfigInput
    from ..models.model_pricing_entry_input import ModelPricingEntryInput


T = TypeVar("T", bound="ModelCreate")


@_attrs_define(repr=False)
class ModelCreate:
    """
    Attributes:
        config (ModelConfigInput):
        name (str):
        provider_id (str):
        catalog_ref (CatalogRef | None | Omit):
        description (str | Omit):
        enabled (bool | Omit):
        key (None | str | Omit):
        pricing (ModelPricingEntryInput | None | Omit):
        pricing_mode (PricingMode | Omit):
    """

    config: ModelConfigInput
    name: str
    provider_id: str
    catalog_ref: CatalogRef | Omit | None = OMIT
    description: str | Omit = OMIT
    enabled: bool | Omit = OMIT
    key: str | Omit | None = OMIT
    pricing: ModelPricingEntryInput | Omit | None = OMIT
    pricing_mode: PricingMode | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.catalog_ref import CatalogRef
        from ..models.model_pricing_entry_input import ModelPricingEntryInput

        config = self.config.to_dict()

        name = self.name

        provider_id = self.provider_id

        catalog_ref: dict[str, Any] | Omit | None
        if isinstance(self.catalog_ref, Omit):
            catalog_ref = OMIT
        elif isinstance(self.catalog_ref, CatalogRef):
            catalog_ref = self.catalog_ref.to_dict()
        else:
            catalog_ref = self.catalog_ref

        description = self.description

        enabled = self.enabled

        key: str | Omit | None
        if isinstance(self.key, Omit):
            key = OMIT
        else:
            key = self.key

        pricing: dict[str, Any] | Omit | None
        if isinstance(self.pricing, Omit):
            pricing = OMIT
        elif isinstance(self.pricing, ModelPricingEntryInput):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        pricing_mode: str | Omit = OMIT
        if not isinstance(self.pricing_mode, Omit):
            pricing_mode = self.pricing_mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "config": config,
                "name": name,
                "provider_id": provider_id,
            }
        )
        if catalog_ref is not OMIT:
            field_dict["catalog_ref"] = catalog_ref
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if key is not OMIT:
            field_dict["key"] = key
        if pricing is not OMIT:
            field_dict["pricing"] = pricing
        if pricing_mode is not OMIT:
            field_dict["pricing_mode"] = pricing_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.catalog_ref import CatalogRef
        from ..models.model_config_input import ModelConfigInput
        from ..models.model_pricing_entry_input import ModelPricingEntryInput

        d = dict(src_dict)
        config = ModelConfigInput.from_dict(d.pop("config"))

        name = d.pop("name")

        provider_id = d.pop("provider_id")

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

        description = d.pop("description", OMIT)

        enabled = d.pop("enabled", OMIT)

        def _parse_key(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        key = _parse_key(d.pop("key", OMIT))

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

        _pricing_mode = d.pop("pricing_mode", OMIT)
        pricing_mode: PricingMode | Omit
        if isinstance(_pricing_mode, Omit):
            pricing_mode = OMIT
        else:
            pricing_mode = PricingMode(_pricing_mode)

        model_create = cls(
            config=config,
            name=name,
            provider_id=provider_id,
            catalog_ref=catalog_ref,
            description=description,
            enabled=enabled,
            key=key,
            pricing=pricing,
            pricing_mode=pricing_mode,
        )

        return model_create
