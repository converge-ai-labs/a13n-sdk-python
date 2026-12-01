from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.provider_create_config import ProviderCreateConfig
    from ..models.provider_create_credential_type_0 import ProviderCreateCredentialType0
    from ..models.provider_create_extra_headers import ProviderCreateExtraHeaders


T = TypeVar("T", bound="ProviderCreate")


@_attrs_define(repr=False)
class ProviderCreate:
    """
    Attributes:
        name (str):
        type_ (str):
        config (ProviderCreateConfig | Omit):
        credential (None | ProviderCreateCredentialType0 | Omit):
        enabled (bool | Omit):
        extra_headers (ProviderCreateExtraHeaders | Omit):
    """

    name: str
    type_: str
    config: ProviderCreateConfig | Omit = OMIT
    credential: ProviderCreateCredentialType0 | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    extra_headers: ProviderCreateExtraHeaders | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_create_credential_type_0 import ProviderCreateCredentialType0

        name = self.name

        type_ = self.type_

        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, ProviderCreateCredentialType0):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        enabled = self.enabled

        extra_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extra_headers, Omit):
            extra_headers = self.extra_headers.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if config is not OMIT:
            field_dict["config"] = config
        if credential is not OMIT:
            field_dict["credential"] = credential
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if extra_headers is not OMIT:
            field_dict["extra_headers"] = extra_headers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_create_config import ProviderCreateConfig
        from ..models.provider_create_credential_type_0 import ProviderCreateCredentialType0
        from ..models.provider_create_extra_headers import ProviderCreateExtraHeaders

        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        _config = d.pop("config", OMIT)
        config: ProviderCreateConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = ProviderCreateConfig.from_dict(_config)

        def _parse_credential(data: object) -> ProviderCreateCredentialType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credential_type_0 = ProviderCreateCredentialType0.from_dict(data)

                return credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProviderCreateCredentialType0 | Omit | None, data)

        credential = _parse_credential(d.pop("credential", OMIT))

        enabled = d.pop("enabled", OMIT)

        _extra_headers = d.pop("extra_headers", OMIT)
        extra_headers: ProviderCreateExtraHeaders | Omit
        if isinstance(_extra_headers, Omit):
            extra_headers = OMIT
        else:
            extra_headers = ProviderCreateExtraHeaders.from_dict(_extra_headers)

        provider_create = cls(
            name=name,
            type_=type_,
            config=config,
            credential=credential,
            enabled=enabled,
            extra_headers=extra_headers,
        )

        return provider_create
