from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="DynamicSubagentsOutput")


@_attrs_define(repr=False)
class DynamicSubagentsOutput:
    """Root-only task-specific delegation within the parent's capability boundary.

    Attributes:
        allowed_models (list[str] | Omit):
        default_model (None | str | Omit):
        default_thinking (bool | None | str | Omit):
        enabled (bool | Omit):
    """

    allowed_models: list[str] | Omit = OMIT
    default_model: str | Omit | None = OMIT
    default_thinking: bool | str | Omit | None = OMIT
    enabled: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        allowed_models: list[str] | Omit = OMIT
        if not isinstance(self.allowed_models, Omit):
            allowed_models = self.allowed_models

        default_model: str | Omit | None
        if isinstance(self.default_model, Omit):
            default_model = OMIT
        else:
            default_model = self.default_model

        default_thinking: bool | str | Omit | None
        if isinstance(self.default_thinking, Omit):
            default_thinking = OMIT
        else:
            default_thinking = self.default_thinking

        enabled = self.enabled

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if allowed_models is not OMIT:
            field_dict["allowed_models"] = allowed_models
        if default_model is not OMIT:
            field_dict["default_model"] = default_model
        if default_thinking is not OMIT:
            field_dict["default_thinking"] = default_thinking
        if enabled is not OMIT:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_models = cast(list[str], d.pop("allowed_models", OMIT))

        def _parse_default_model(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        default_model = _parse_default_model(d.pop("default_model", OMIT))

        def _parse_default_thinking(data: object) -> bool | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "949e91169ac1")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                return cast(bool, data)
            raise ValueError("Value does not match its Service union branch")

        default_thinking = _parse_default_thinking(d.pop("default_thinking", OMIT))

        enabled = d.pop("enabled", OMIT)

        dynamic_subagents_output = cls(
            allowed_models=allowed_models,
            default_model=default_model,
            default_thinking=default_thinking,
            enabled=enabled,
        )

        return dynamic_subagents_output
