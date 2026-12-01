from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.candidate_apply_mode import CandidateApplyMode
from ..types import OMIT, Omit

T = TypeVar("T", bound="CandidateApply")


@_attrs_define(repr=False)
class CandidateApply:
    """
    Attributes:
        candidate_seq (int):
        target_seq (int):
        mode (CandidateApplyMode | Omit):
    """

    candidate_seq: int
    target_seq: int
    mode: CandidateApplyMode | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        candidate_seq = self.candidate_seq

        target_seq = self.target_seq

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "candidate_seq": candidate_seq,
                "target_seq": target_seq,
            }
        )
        if mode is not OMIT:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        candidate_seq = d.pop("candidate_seq")

        target_seq = d.pop("target_seq")

        _mode = d.pop("mode", OMIT)
        mode: CandidateApplyMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = CandidateApplyMode(_mode)

        candidate_apply = cls(
            candidate_seq=candidate_seq,
            target_seq=target_seq,
            mode=mode,
        )

        return candidate_apply
