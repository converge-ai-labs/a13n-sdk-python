from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.execution_override import ExecutionOverride
    from ..models.mcp_headers import McpHeaders
    from ..models.thread_update_labels import ThreadUpdateLabels


T = TypeVar("T", bound="ThreadUpdate")


@_attrs_define(repr=False)
class ThreadUpdate:
    """
    Attributes:
        execution (ExecutionOverride | None | Omit):
        labels (ThreadUpdateLabels | Omit):
        mcp_headers (McpHeaders | Omit):
    """

    execution: ExecutionOverride | Omit | None = OMIT
    labels: ThreadUpdateLabels | Omit = OMIT
    mcp_headers: McpHeaders | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_override import ExecutionOverride

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        mcp_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.mcp_headers, Omit):
            mcp_headers = self.mcp_headers.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if execution is not OMIT:
            field_dict["execution"] = execution
        if labels is not OMIT:
            field_dict["labels"] = labels
        if mcp_headers is not OMIT:
            field_dict["mcp_headers"] = mcp_headers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_override import ExecutionOverride
        from ..models.mcp_headers import McpHeaders
        from ..models.thread_update_labels import ThreadUpdateLabels

        d = dict(src_dict)

        def _parse_execution(data: object) -> ExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                execution_type_0 = ExecutionOverride.from_dict(data)

                return execution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionOverride | Omit | None, data)

        execution = _parse_execution(d.pop("execution", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: ThreadUpdateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = ThreadUpdateLabels.from_dict(_labels)

        _mcp_headers = d.pop("mcp_headers", OMIT)
        mcp_headers: McpHeaders | Omit
        if isinstance(_mcp_headers, Omit):
            mcp_headers = OMIT
        else:
            mcp_headers = McpHeaders.from_dict(_mcp_headers)

        thread_update = cls(
            execution=execution,
            labels=labels,
            mcp_headers=mcp_headers,
        )

        return thread_update
