from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.configuration import Configuration
    from ..models.credentials import Credentials


T = TypeVar("T", bound="DataSourceUpdate")


@_attrs_define(repr=False)
class DataSourceUpdate:
    """
    Attributes:
        config (Configuration | None | Omit):
        enabled (bool | None | Omit):
        export_credentials (Credentials | None | Omit):
        name (None | str | Omit):
        query_credentials (Credentials | None | Omit):
    """

    config: Configuration | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    export_credentials: Credentials | Omit | None = OMIT
    name: str | Omit | None = OMIT
    query_credentials: Credentials | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.configuration import Configuration
        from ..models.credentials import Credentials

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, Configuration):
            config = self.config.to_dict()
        else:
            config = self.config

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        export_credentials: dict[str, Any] | Omit | None
        if isinstance(self.export_credentials, Omit):
            export_credentials = OMIT
        elif isinstance(self.export_credentials, Credentials):
            export_credentials = self.export_credentials.to_dict()
        else:
            export_credentials = self.export_credentials

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        query_credentials: dict[str, Any] | Omit | None
        if isinstance(self.query_credentials, Omit):
            query_credentials = OMIT
        elif isinstance(self.query_credentials, Credentials):
            query_credentials = self.query_credentials.to_dict()
        else:
            query_credentials = self.query_credentials

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if export_credentials is not OMIT:
            field_dict["export_credentials"] = export_credentials
        if name is not OMIT:
            field_dict["name"] = name
        if query_credentials is not OMIT:
            field_dict["query_credentials"] = query_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration import Configuration
        from ..models.credentials import Credentials

        d = dict(src_dict)

        def _parse_config(data: object) -> Configuration | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = Configuration.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Configuration | Omit | None, data)

        config = _parse_config(d.pop("config", OMIT))

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        def _parse_export_credentials(data: object) -> Credentials | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                export_credentials_type_0 = Credentials.from_dict(data)

                return export_credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Credentials | Omit | None, data)

        export_credentials = _parse_export_credentials(d.pop("export_credentials", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_query_credentials(data: object) -> Credentials | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                query_credentials_type_0 = Credentials.from_dict(data)

                return query_credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Credentials | Omit | None, data)

        query_credentials = _parse_query_credentials(d.pop("query_credentials", OMIT))

        data_source_update = cls(
            config=config,
            enabled=enabled,
            export_credentials=export_credentials,
            name=name,
            query_credentials=query_credentials,
        )

        return data_source_update
