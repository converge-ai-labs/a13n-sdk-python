from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_cost_quote_source import ModelCostQuoteSource
from ..models.pricing_status import PricingStatus

if TYPE_CHECKING:
    from ..models.model_pricing_entry_output import ModelPricingEntryOutput


T = TypeVar("T", bound="ModelPricing")


@_attrs_define(repr=False)
class ModelPricing:
    """Current price policy projection. It does not participate in Model versioning.

    Attributes:
        effective_pricing (ModelPricingEntryOutput | None):
        source (ModelCostQuoteSource | None):
        status (PricingStatus):
    """

    effective_pricing: ModelPricingEntryOutput | None
    source: ModelCostQuoteSource | None
    status: PricingStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_pricing_entry_output import ModelPricingEntryOutput

        effective_pricing: dict[str, Any] | None
        if isinstance(self.effective_pricing, ModelPricingEntryOutput):
            effective_pricing = self.effective_pricing.to_dict()
        else:
            effective_pricing = self.effective_pricing

        source: str | None
        if isinstance(self.source, ModelCostQuoteSource):
            source = self.source.value
        else:
            source = self.source

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "effective_pricing": effective_pricing,
                "source": source,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_pricing_entry_output import ModelPricingEntryOutput

        d = dict(src_dict)

        def _parse_effective_pricing(data: object) -> ModelPricingEntryOutput | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                effective_pricing_type_0 = ModelPricingEntryOutput.from_dict(data)

                return effective_pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelPricingEntryOutput | None, data)

        effective_pricing = _parse_effective_pricing(d.pop("effective_pricing"))

        def _parse_source(data: object) -> ModelCostQuoteSource | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_0 = ModelCostQuoteSource(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelCostQuoteSource | None, data)

        source = _parse_source(d.pop("source"))

        status = PricingStatus(d.pop("status"))

        model_pricing = cls(
            effective_pricing=effective_pricing,
            source=source,
            status=status,
        )

        model_pricing.additional_properties = d
        return model_pricing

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
