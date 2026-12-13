from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.query_data import QueryData


T = TypeVar("T", bound="QueryResult")


@_attrs_define(repr=False)
class QueryResult:
    """
    Attributes:
        data (QueryData):
        status (Literal['success']):
        infos (list[str] | Omit):
        warnings (list[str] | Omit):
    """

    data: QueryData
    status: Literal["success"]
    infos: list[str] | Omit = OMIT
    warnings: list[str] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = self.data.to_dict()

        status = self.status

        infos: list[str] | Omit = OMIT
        if not isinstance(self.infos, Omit):
            infos = self.infos

        warnings: list[str] | Omit = OMIT
        if not isinstance(self.warnings, Omit):
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "status": status,
            }
        )
        if infos is not OMIT:
            field_dict["infos"] = infos
        if warnings is not OMIT:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_data import QueryData

        d = dict(src_dict)
        data = QueryData.from_dict(d.pop("data"))

        status = d.pop("status")
        if status != "success" or type(status) is not str:
            raise ValueError("status does not match its Service const")
        status = cast(Literal["success"], status)

        infos = cast(list[str], d.pop("infos", OMIT))

        warnings = cast(list[str], d.pop("warnings", OMIT))

        query_result = cls(
            data=data,
            status=status,
            infos=infos,
            warnings=warnings,
        )

        query_result.additional_properties = d
        return query_result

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
