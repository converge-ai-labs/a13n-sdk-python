from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.model_price_rule_output import ModelPriceRuleOutput


T = TypeVar("T", bound="ModelPricingEntryOutput")


@_attrs_define(repr=False)
class ModelPricingEntryOutput:
    """Service pricing declaration; the HTTP field names the unit explicitly.

    Attributes:
        model (str):
        provider (str):
        rules (list[ModelPriceRuleOutput]):
        source (str):
        source_revision (str):
        context_window_tokens (int | None | Omit):
        source_url (None | str | Omit):
    """

    model: str
    provider: str
    rules: list[ModelPriceRuleOutput]
    source: str
    source_revision: str
    context_window_tokens: int | Omit | None = OMIT
    source_url: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        provider = self.provider

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        source = self.source

        source_revision = self.source_revision

        context_window_tokens: int | Omit | None
        if isinstance(self.context_window_tokens, Omit):
            context_window_tokens = OMIT
        else:
            context_window_tokens = self.context_window_tokens

        source_url: str | Omit | None
        if isinstance(self.source_url, Omit):
            source_url = OMIT
        else:
            source_url = self.source_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
                "provider": provider,
                "rules": rules,
                "source": source,
                "source_revision": source_revision,
            }
        )
        if context_window_tokens is not OMIT:
            field_dict["context_window_tokens"] = context_window_tokens
        if source_url is not OMIT:
            field_dict["source_url"] = source_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_price_rule_output import ModelPriceRuleOutput

        d = dict(src_dict)
        model = d.pop("model")

        provider = d.pop("provider")

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = ModelPriceRuleOutput.from_dict(rules_item_data)

            rules.append(rules_item)

        source = d.pop("source")

        source_revision = d.pop("source_revision")

        def _parse_context_window_tokens(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        context_window_tokens = _parse_context_window_tokens(d.pop("context_window_tokens", OMIT))

        def _parse_source_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        source_url = _parse_source_url(d.pop("source_url", OMIT))

        model_pricing_entry_output = cls(
            model=model,
            provider=provider,
            rules=rules,
            source=source,
            source_revision=source_revision,
            context_window_tokens=context_window_tokens,
            source_url=source_url,
        )

        return model_pricing_entry_output
