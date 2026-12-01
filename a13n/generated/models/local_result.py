from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.export_health import ExportHealth
    from ..models.history import History
    from ..models.observation import Observation


T = TypeVar("T", bound="LocalResult")


@_attrs_define(repr=False)
class LocalResult:
    """
    Attributes:
        history (History):
        observation (Observation):
        export (ExportHealth | None | Omit):
        source (Literal['temporary'] | Omit):
    """

    history: History
    observation: Observation
    export: ExportHealth | Omit | None = OMIT
    source: Literal["temporary"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.export_health import ExportHealth

        history = self.history.to_dict()

        observation = self.observation.to_dict()

        export: dict[str, Any] | Omit | None
        if isinstance(self.export, Omit):
            export = OMIT
        elif isinstance(self.export, ExportHealth):
            export = self.export.to_dict()
        else:
            export = self.export

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "history": history,
                "observation": observation,
            }
        )
        if export is not OMIT:
            field_dict["export"] = export
        if source is not OMIT:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.export_health import ExportHealth
        from ..models.history import History
        from ..models.observation import Observation

        d = dict(src_dict)
        history = History.from_dict(d.pop("history"))

        observation = Observation.from_dict(d.pop("observation"))

        def _parse_export(data: object) -> ExportHealth | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                export_type_0 = ExportHealth.from_dict(data)

                return export_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExportHealth | Omit | None, data)

        export = _parse_export(d.pop("export", OMIT))

        source = cast(Literal["temporary"] | Omit, d.pop("source", OMIT))
        if source != "temporary" and not isinstance(source, Omit):
            raise ValueError(f"source must match const 'temporary', got '{source}'")

        local_result = cls(
            history=history,
            observation=observation,
            export=export,
            source=source,
        )

        local_result.additional_properties = d
        return local_result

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
