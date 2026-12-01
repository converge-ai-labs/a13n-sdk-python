from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.child_environment_policy_mode import ChildEnvironmentPolicyMode
from ..types import OMIT, Omit

T = TypeVar("T", bound="ChildEnvironmentPolicy")


@_attrs_define(repr=False)
class ChildEnvironmentPolicy:
    """What a child run mounts: no environment, the parent's, or a new one from `template_id`.

    Attributes:
        mode (ChildEnvironmentPolicyMode | Omit):
        template_id (None | str | Omit):
    """

    mode: ChildEnvironmentPolicyMode | Omit = OMIT
    template_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        template_id: str | Omit | None
        if isinstance(self.template_id, Omit):
            template_id = OMIT
        else:
            template_id = self.template_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mode is not OMIT:
            field_dict["mode"] = mode
        if template_id is not OMIT:
            field_dict["template_id"] = template_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", OMIT)
        mode: ChildEnvironmentPolicyMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = ChildEnvironmentPolicyMode(_mode)

        def _parse_template_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        template_id = _parse_template_id(d.pop("template_id", OMIT))

        child_environment_policy = cls(
            mode=mode,
            template_id=template_id,
        )

        return child_environment_policy
