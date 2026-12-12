from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="FileUnderstandingPolicy")


@_attrs_define(repr=False)
class FileUnderstandingPolicy:
    """Bound request-time descriptions of files the serving model cannot read.

    Attributes:
        enabled (bool | Omit):
        max_files_per_request (int | Omit):
        max_output_chars (int | Omit):
    """

    enabled: bool | Omit = OMIT
    max_files_per_request: int | Omit = OMIT
    max_output_chars: int | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        max_files_per_request = self.max_files_per_request

        max_output_chars = self.max_output_chars

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if max_files_per_request is not OMIT:
            field_dict["max_files_per_request"] = max_files_per_request
        if max_output_chars is not OMIT:
            field_dict["max_output_chars"] = max_output_chars

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", OMIT)

        max_files_per_request = d.pop("max_files_per_request", OMIT)

        max_output_chars = d.pop("max_output_chars", OMIT)

        file_understanding_policy = cls(
            enabled=enabled,
            max_files_per_request=max_files_per_request,
            max_output_chars=max_output_chars,
        )

        return file_understanding_policy
