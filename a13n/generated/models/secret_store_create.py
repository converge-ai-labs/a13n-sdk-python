from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.secret_store_create_config import SecretStoreCreateConfig
    from ..models.secret_store_create_credential import SecretStoreCreateCredential


T = TypeVar("T", bound="SecretStoreCreate")


@_attrs_define(repr=False)
class SecretStoreCreate:
    """
    Attributes:
        name (str):
        type_ (str):
        config (SecretStoreCreateConfig | Omit):
        credential (SecretStoreCreateCredential | Omit):
        description (str | Omit):
        enabled (bool | Omit):
        profile (None | str | Omit):
    """

    name: str
    type_: str
    config: SecretStoreCreateConfig | Omit = OMIT
    credential: SecretStoreCreateCredential | Omit = OMIT
    description: str | Omit = OMIT
    enabled: bool | Omit = OMIT
    profile: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        credential: dict[str, Any] | Omit = OMIT
        if not isinstance(self.credential, Omit):
            credential = self.credential.to_dict()

        description = self.description

        enabled = self.enabled

        profile: str | Omit | None
        if isinstance(self.profile, Omit):
            profile = OMIT
        else:
            profile = self.profile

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
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if profile is not OMIT:
            field_dict["profile"] = profile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.secret_store_create_config import SecretStoreCreateConfig
        from ..models.secret_store_create_credential import SecretStoreCreateCredential

        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        _config = d.pop("config", OMIT)
        config: SecretStoreCreateConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = SecretStoreCreateConfig.from_dict(_config)

        _credential = d.pop("credential", OMIT)
        credential: SecretStoreCreateCredential | Omit
        if isinstance(_credential, Omit):
            credential = OMIT
        else:
            credential = SecretStoreCreateCredential.from_dict(_credential)

        description = d.pop("description", OMIT)

        enabled = d.pop("enabled", OMIT)

        def _parse_profile(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        profile = _parse_profile(d.pop("profile", OMIT))

        secret_store_create = cls(
            name=name,
            type_=type_,
            config=config,
            credential=credential,
            description=description,
            enabled=enabled,
            profile=profile,
        )

        return secret_store_create
