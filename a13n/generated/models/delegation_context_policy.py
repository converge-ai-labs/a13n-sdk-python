from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.delegation_context_policy_history import DelegationContextPolicyHistory
from ..models.delegation_context_policy_task_state import DelegationContextPolicyTaskState
from ..types import OMIT, Omit

T = TypeVar("T", bound="DelegationContextPolicy")


@_attrs_define(repr=False)
class DelegationContextPolicy:
    """
    Attributes:
        history (DelegationContextPolicyHistory | Omit):
        include_task (bool | Omit):
        task_state (DelegationContextPolicyTaskState | Omit):
    """

    history: DelegationContextPolicyHistory | Omit = OMIT
    include_task: bool | Omit = OMIT
    task_state: DelegationContextPolicyTaskState | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        history: str | Omit = OMIT
        if not isinstance(self.history, Omit):
            history = self.history.value

        include_task = self.include_task

        task_state: str | Omit = OMIT
        if not isinstance(self.task_state, Omit):
            task_state = self.task_state.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if history is not OMIT:
            field_dict["history"] = history
        if include_task is not OMIT:
            field_dict["include_task"] = include_task
        if task_state is not OMIT:
            field_dict["task_state"] = task_state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _history = d.pop("history", OMIT)
        history: DelegationContextPolicyHistory | Omit
        if isinstance(_history, Omit):
            history = OMIT
        else:
            history = DelegationContextPolicyHistory(_history)

        include_task = d.pop("include_task", OMIT)

        _task_state = d.pop("task_state", OMIT)
        task_state: DelegationContextPolicyTaskState | Omit
        if isinstance(_task_state, Omit):
            task_state = OMIT
        else:
            task_state = DelegationContextPolicyTaskState(_task_state)

        delegation_context_policy = cls(
            history=history,
            include_task=include_task,
            task_state=task_state,
        )

        return delegation_context_policy
