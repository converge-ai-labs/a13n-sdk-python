from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.provider_update_config_type_0 import ProviderUpdateConfigType0
    from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0
    from ..models.provider_update_extra_headers import ProviderUpdateExtraHeaders


T = TypeVar("T", bound="ProviderUpdate")


@_attrs_define(repr=False)
class ProviderUpdate:
    """
    Attributes:
        config (None | ProviderUpdateConfigType0 | Omit):
        credential (None | ProviderUpdateCredentialType0 | Omit):
        enabled (bool | None | Omit):
        extra_headers (ProviderUpdateExtraHeaders | Omit):
        name (None | str | Omit):
    """

    config: ProviderUpdateConfigType0 | Omit | None = OMIT
    credential: ProviderUpdateCredentialType0 | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    extra_headers: ProviderUpdateExtraHeaders | Omit = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_update_config_type_0 import ProviderUpdateConfigType0
        from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, ProviderUpdateConfigType0):
            config = self.config.to_dict()
        else:
            config = self.config

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, ProviderUpdateCredentialType0):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        extra_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extra_headers, Omit):
            extra_headers = self.extra_headers.to_dict()

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if credential is not OMIT:
            field_dict["credential"] = credential
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if extra_headers is not OMIT:
            field_dict["extra_headers"] = extra_headers
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_update_config_type_0 import ProviderUpdateConfigType0
        from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0
        from ..models.provider_update_extra_headers import ProviderUpdateExtraHeaders

        d = dict(src_dict)

        def _parse_config(data: object) -> ProviderUpdateConfigType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = ProviderUpdateConfigType0.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProviderUpdateConfigType0 | Omit | None, data)

        config = _parse_config(d.pop("config", OMIT))

        def _parse_credential(data: object) -> ProviderUpdateCredentialType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credential_type_0 = ProviderUpdateCredentialType0.from_dict(data)

                return credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProviderUpdateCredentialType0 | Omit | None, data)

        credential = _parse_credential(d.pop("credential", OMIT))

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        _extra_headers = d.pop("extra_headers", OMIT)
        extra_headers: ProviderUpdateExtraHeaders | Omit
        if isinstance(_extra_headers, Omit):
            extra_headers = OMIT
        else:
            extra_headers = ProviderUpdateExtraHeaders.from_dict(_extra_headers)

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        provider_update = cls(
            config=config,
            credential=credential,
            enabled=enabled,
            extra_headers=extra_headers,
            name=name,
        )

        return provider_update
