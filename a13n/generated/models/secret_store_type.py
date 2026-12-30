from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.secret_store_type_configuration_schema import SecretStoreTypeConfigurationSchema
    from ..models.secret_store_type_credential_schema import SecretStoreTypeCredentialSchema


T = TypeVar("T", bound="SecretStoreType")


@_attrs_define(repr=False)
class SecretStoreType:
    """
    Attributes:
        configuration_schema (SecretStoreTypeConfigurationSchema):
        credential_schema (SecretStoreTypeCredentialSchema):
        profiles (list[str]):
        requires_field (bool):
        type_ (str):
    """

    configuration_schema: SecretStoreTypeConfigurationSchema
    credential_schema: SecretStoreTypeCredentialSchema
    profiles: list[str]
    requires_field: bool
    type_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configuration_schema = self.configuration_schema.to_dict()

        credential_schema = self.credential_schema.to_dict()

        profiles = self.profiles

        requires_field = self.requires_field

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configuration_schema": configuration_schema,
                "credential_schema": credential_schema,
                "profiles": profiles,
                "requires_field": requires_field,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.secret_store_type_configuration_schema import SecretStoreTypeConfigurationSchema
        from ..models.secret_store_type_credential_schema import SecretStoreTypeCredentialSchema

        d = dict(src_dict)
        configuration_schema = SecretStoreTypeConfigurationSchema.from_dict(d.pop("configuration_schema"))

        credential_schema = SecretStoreTypeCredentialSchema.from_dict(d.pop("credential_schema"))

        profiles = cast(list[str], d.pop("profiles"))

        requires_field = d.pop("requires_field")

        type_ = d.pop("type")

        secret_store_type = cls(
            configuration_schema=configuration_schema,
            credential_schema=credential_schema,
            profiles=profiles,
            requires_field=requires_field,
            type_=type_,
        )

        secret_store_type.additional_properties = d
        return secret_store_type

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
