from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.provider_update_config import ProviderUpdateConfig
    from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0
    from ..models.provider_update_extra_headers import ProviderUpdateExtraHeaders


T = TypeVar("T", bound="ProviderUpdate")


@_attrs_define(repr=False)
class ProviderUpdate:
    """
    Attributes:
        config (ProviderUpdateConfig | Omit):
        credential (None | ProviderUpdateCredentialType0 | Omit):
        enabled (bool | Omit):
        extra_headers (ProviderUpdateExtraHeaders | Omit):
        name (str | Omit):
    """

    config: ProviderUpdateConfig | Omit = OMIT
    credential: ProviderUpdateCredentialType0 | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    extra_headers: ProviderUpdateExtraHeaders | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0

        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, ProviderUpdateCredentialType0):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        enabled = self.enabled

        extra_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extra_headers, Omit):
            extra_headers = self.extra_headers.to_dict()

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
        from ..models.provider_update_config import ProviderUpdateConfig
        from ..models.provider_update_credential_type_0 import ProviderUpdateCredentialType0
        from ..models.provider_update_extra_headers import ProviderUpdateExtraHeaders

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: ProviderUpdateConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = ProviderUpdateConfig.from_dict(_config)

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

        enabled = d.pop("enabled", OMIT)

        _extra_headers = d.pop("extra_headers", OMIT)
        extra_headers: ProviderUpdateExtraHeaders | Omit
        if isinstance(_extra_headers, Omit):
            extra_headers = OMIT
        else:
            extra_headers = ProviderUpdateExtraHeaders.from_dict(_extra_headers)

        name = d.pop("name", OMIT)

        provider_update = cls(
            config=config,
            credential=credential,
            enabled=enabled,
            extra_headers=extra_headers,
            name=name,
        )

        return provider_update
