from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.credential_mode import CredentialMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.authentication_case import AuthenticationCase


T = TypeVar("T", bound="Authentication")


@_attrs_define(repr=False)
class Authentication:
    """
    Attributes:
        cases (list[AuthenticationCase] | Omit):
        mode (CredentialMode | Omit):
    """

    cases: list[AuthenticationCase] | Omit = OMIT
    mode: CredentialMode | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        cases: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.cases, Omit):
            cases = []
            for cases_item_data in self.cases:
                cases_item = cases_item_data.to_dict()
                cases.append(cases_item)

        mode: str | Omit = OMIT
        if not isinstance(self.mode, Omit):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cases is not OMIT:
            field_dict["cases"] = cases
        if mode is not OMIT:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authentication_case import AuthenticationCase

        d = dict(src_dict)
        _cases = d.pop("cases", OMIT)
        cases: list[AuthenticationCase] | Omit = OMIT
        if _cases is not OMIT:
            cases = []
            for cases_item_data in _cases:
                cases_item = AuthenticationCase.from_dict(cases_item_data)

                cases.append(cases_item)

        _mode = d.pop("mode", OMIT)
        mode: CredentialMode | Omit
        if isinstance(_mode, Omit):
            mode = OMIT
        else:
            mode = CredentialMode(_mode)

        authentication = cls(
            cases=cases,
            mode=mode,
        )

        return authentication
