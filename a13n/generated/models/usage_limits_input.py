from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

T = TypeVar("T", bound="UsageLimitsInput")


@_attrs_define(repr=False)
class UsageLimitsInput:
    """Limits on model usage.

    The request count is tracked by Pydantic AI, and the request limit is checked at the start of each step of the
    agent loop. Token counts are provided in responses from the model: response-token limits are checked after each
    response, and output usage carried into the next request is also checked against the output-token limit before
    the request.

    The limits are checked against the run's [`RunUsage`][pydantic_ai.usage.RunUsage], which starts from the usage
    the run carries in. A run given `conversation=` or `usage=` counts on from that usage, so the limits cover the
    earlier runs as well as this one. A run given only `message_history=` starts from zero. To limit what each turn of
    a conversation adds, see [Limiting each turn of a conversation](../agent.md#limiting-each-turn-of-a-conversation).

    Each of the limits can be set to `None` to disable that limit.

        Attributes:
            cost_limit (float | None | str | Omit):
            count_tokens_before_request (bool | Omit):
            input_tokens_limit (int | None | Omit):
            output_tokens_limit (int | None | Omit):
            per_request_input_tokens_limit (int | None | Omit):
            request_limit (int | None | Omit):
            tool_calls_limit (int | None | Omit):
            total_tokens_limit (int | None | Omit):
    """

    cost_limit: float | str | Omit | None = OMIT
    count_tokens_before_request: bool | Omit = OMIT
    input_tokens_limit: int | Omit | None = OMIT
    output_tokens_limit: int | Omit | None = OMIT
    per_request_input_tokens_limit: int | Omit | None = OMIT
    request_limit: int | Omit | None = OMIT
    tool_calls_limit: int | Omit | None = OMIT
    total_tokens_limit: int | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cost_limit: float | str | Omit | None
        if isinstance(self.cost_limit, Omit):
            cost_limit = OMIT
        else:
            cost_limit = self.cost_limit

        count_tokens_before_request = self.count_tokens_before_request

        input_tokens_limit: int | Omit | None
        if isinstance(self.input_tokens_limit, Omit):
            input_tokens_limit = OMIT
        else:
            input_tokens_limit = self.input_tokens_limit

        output_tokens_limit: int | Omit | None
        if isinstance(self.output_tokens_limit, Omit):
            output_tokens_limit = OMIT
        else:
            output_tokens_limit = self.output_tokens_limit

        per_request_input_tokens_limit: int | Omit | None
        if isinstance(self.per_request_input_tokens_limit, Omit):
            per_request_input_tokens_limit = OMIT
        else:
            per_request_input_tokens_limit = self.per_request_input_tokens_limit

        request_limit: int | Omit | None
        if isinstance(self.request_limit, Omit):
            request_limit = OMIT
        else:
            request_limit = self.request_limit

        tool_calls_limit: int | Omit | None
        if isinstance(self.tool_calls_limit, Omit):
            tool_calls_limit = OMIT
        else:
            tool_calls_limit = self.tool_calls_limit

        total_tokens_limit: int | Omit | None
        if isinstance(self.total_tokens_limit, Omit):
            total_tokens_limit = OMIT
        else:
            total_tokens_limit = self.total_tokens_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cost_limit is not OMIT:
            field_dict["cost_limit"] = cost_limit
        if count_tokens_before_request is not OMIT:
            field_dict["count_tokens_before_request"] = count_tokens_before_request
        if input_tokens_limit is not OMIT:
            field_dict["input_tokens_limit"] = input_tokens_limit
        if output_tokens_limit is not OMIT:
            field_dict["output_tokens_limit"] = output_tokens_limit
        if per_request_input_tokens_limit is not OMIT:
            field_dict["per_request_input_tokens_limit"] = per_request_input_tokens_limit
        if request_limit is not OMIT:
            field_dict["request_limit"] = request_limit
        if tool_calls_limit is not OMIT:
            field_dict["tool_calls_limit"] = tool_calls_limit
        if total_tokens_limit is not OMIT:
            field_dict["total_tokens_limit"] = total_tokens_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cost_limit(data: object) -> float | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "b594ca7432cb")
            if branch == 0:
                return cast(float, data)
            if branch == 1:
                return cast(str, data)
            raise ValueError("Value does not match its Service union branch")

        cost_limit = _parse_cost_limit(d.pop("cost_limit", OMIT))

        count_tokens_before_request = d.pop("count_tokens_before_request", OMIT)

        def _parse_input_tokens_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        input_tokens_limit = _parse_input_tokens_limit(d.pop("input_tokens_limit", OMIT))

        def _parse_output_tokens_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        output_tokens_limit = _parse_output_tokens_limit(d.pop("output_tokens_limit", OMIT))

        def _parse_per_request_input_tokens_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        per_request_input_tokens_limit = _parse_per_request_input_tokens_limit(
            d.pop("per_request_input_tokens_limit", OMIT)
        )

        def _parse_request_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        request_limit = _parse_request_limit(d.pop("request_limit", OMIT))

        def _parse_tool_calls_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        tool_calls_limit = _parse_tool_calls_limit(d.pop("tool_calls_limit", OMIT))

        def _parse_total_tokens_limit(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        total_tokens_limit = _parse_total_tokens_limit(d.pop("total_tokens_limit", OMIT))

        usage_limits_input = cls(
            cost_limit=cost_limit,
            count_tokens_before_request=count_tokens_before_request,
            input_tokens_limit=input_tokens_limit,
            output_tokens_limit=output_tokens_limit,
            per_request_input_tokens_limit=per_request_input_tokens_limit,
            request_limit=request_limit,
            tool_calls_limit=tool_calls_limit,
            total_tokens_limit=total_tokens_limit,
        )

        usage_limits_input.additional_properties = d
        return usage_limits_input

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
