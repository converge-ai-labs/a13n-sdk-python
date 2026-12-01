from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="AgentModelCharacteristics")


@_attrs_define(repr=False)
class AgentModelCharacteristics:
    """The agent's context policy, layered over what the model declares.

    Attributes:
        compact_threshold (float | Omit):
        context_window_tokens (int | None | Omit):
        proactive_context_management_threshold (float | None | Omit):
    """

    compact_threshold: float | Omit = OMIT
    context_window_tokens: int | Omit | None = OMIT
    proactive_context_management_threshold: float | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        compact_threshold = self.compact_threshold

        context_window_tokens: int | Omit | None
        if isinstance(self.context_window_tokens, Omit):
            context_window_tokens = OMIT
        else:
            context_window_tokens = self.context_window_tokens

        proactive_context_management_threshold: float | Omit | None
        if isinstance(self.proactive_context_management_threshold, Omit):
            proactive_context_management_threshold = OMIT
        else:
            proactive_context_management_threshold = self.proactive_context_management_threshold

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if compact_threshold is not OMIT:
            field_dict["compact_threshold"] = compact_threshold
        if context_window_tokens is not OMIT:
            field_dict["context_window_tokens"] = context_window_tokens
        if proactive_context_management_threshold is not OMIT:
            field_dict["proactive_context_management_threshold"] = proactive_context_management_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        compact_threshold = d.pop("compact_threshold", OMIT)

        def _parse_context_window_tokens(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        context_window_tokens = _parse_context_window_tokens(d.pop("context_window_tokens", OMIT))

        def _parse_proactive_context_management_threshold(data: object) -> float | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(float | Omit | None, data)

        proactive_context_management_threshold = _parse_proactive_context_management_threshold(
            d.pop("proactive_context_management_threshold", OMIT)
        )

        agent_model_characteristics = cls(
            compact_threshold=compact_threshold,
            context_window_tokens=context_window_tokens,
            proactive_context_management_threshold=proactive_context_management_threshold,
        )

        return agent_model_characteristics
