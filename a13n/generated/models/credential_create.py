from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.external_secret_ref import ExternalSecretRef


T = TypeVar("T", bound="CredentialCreate")


@_attrs_define(repr=False)
class CredentialCreate:
    """
    Attributes:
        allowed_hosts (list[str]):
        name (str):
        value (str | Omit):
        description (str | Omit):
        secret_ref (ExternalSecretRef | Omit):
    """

    allowed_hosts: list[str]
    name: str
    value: str | Omit = OMIT
    description: str | Omit = OMIT
    secret_ref: ExternalSecretRef | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.value, Omit) == isinstance(self.secret_ref, Omit):
            raise ValueError("Exactly one of value or secret_ref must be provided")
        if self.value is None or self.secret_ref is None:
            raise ValueError("Credential sources cannot be null")
        allowed_hosts = self.allowed_hosts

        name = self.name

        value = self.value

        description = self.description

        secret_ref: dict[str, Any] | Omit = OMIT
        if not isinstance(self.secret_ref, Omit):
            secret_ref = self.secret_ref.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allowed_hosts": allowed_hosts,
                "name": name,
            }
        )
        if not isinstance(value, Omit):
            field_dict["value"] = value
        if not isinstance(description, Omit):
            field_dict["description"] = description
        if not isinstance(secret_ref, Omit):
            field_dict["secret_ref"] = secret_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_secret_ref import ExternalSecretRef

        d = dict(src_dict)
        allowed_hosts = cast(list[str], d.pop("allowed_hosts"))

        name = d.pop("name")

        value = d.pop("value", OMIT)

        description = d.pop("description", OMIT)

        _secret_ref = d.pop("secret_ref", OMIT)
        secret_ref: ExternalSecretRef | Omit
        if isinstance(_secret_ref, Omit):
            secret_ref = OMIT
        else:
            secret_ref = ExternalSecretRef.from_dict(_secret_ref)

        credential_create = cls(
            allowed_hosts=allowed_hosts,
            name=name,
            value=value,
            description=description,
            secret_ref=secret_ref,
        )

        return credential_create
