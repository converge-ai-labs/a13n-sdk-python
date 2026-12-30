from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.secret_store_update_config import SecretStoreUpdateConfig
    from ..models.secret_store_update_credential import SecretStoreUpdateCredential


T = TypeVar("T", bound="SecretStoreUpdate")


@_attrs_define(repr=False)
class SecretStoreUpdate:
    """
    Attributes:
        config (SecretStoreUpdateConfig | Omit):
        credential (SecretStoreUpdateCredential | Omit):
        description (str | Omit):
        enabled (bool | Omit):
        name (str | Omit):
    """

    config: SecretStoreUpdateConfig | Omit = OMIT
    credential: SecretStoreUpdateCredential | Omit = OMIT
    description: str | Omit = OMIT
    enabled: bool | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        config: dict[str, Any] | Omit = OMIT
        if not isinstance(self.config, Omit):
            config = self.config.to_dict()

        credential: dict[str, Any] | Omit = OMIT
        if not isinstance(self.credential, Omit):
            credential = self.credential.to_dict()

        description = self.description

        enabled = self.enabled

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config is not OMIT:
            field_dict["config"] = config
        if credential is not OMIT:
            field_dict["credential"] = credential
        if description is not OMIT:
            field_dict["description"] = description
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.secret_store_update_config import SecretStoreUpdateConfig
        from ..models.secret_store_update_credential import SecretStoreUpdateCredential

        d = dict(src_dict)
        _config = d.pop("config", OMIT)
        config: SecretStoreUpdateConfig | Omit
        if isinstance(_config, Omit):
            config = OMIT
        else:
            config = SecretStoreUpdateConfig.from_dict(_config)

        _credential = d.pop("credential", OMIT)
        credential: SecretStoreUpdateCredential | Omit
        if isinstance(_credential, Omit):
            credential = OMIT
        else:
            credential = SecretStoreUpdateCredential.from_dict(_credential)

        description = d.pop("description", OMIT)

        enabled = d.pop("enabled", OMIT)

        name = d.pop("name", OMIT)

        secret_store_update = cls(
            config=config,
            credential=credential,
            description=description,
            enabled=enabled,
            name=name,
        )

        return secret_store_update
