from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.private_network_access import PrivateNetworkAccess
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.run_configuration_output_extensions import RunConfigurationOutputExtensions


T = TypeVar("T", bound="RunConfigurationOutput")


@_attrs_define(repr=False)
class RunConfigurationOutput:
    """Submitted Run options; null or omitted private network access inherits a host-selected default.

    Attributes:
        allowed_hosts (list[str] | None | Omit): Allowed normalized hostnames/IP literals or regex:<Python pattern>
            rules matched against the entire normalized hostname. Null is unrestricted; an empty array denies all.
        extensions (RunConfigurationOutputExtensions | Omit):
        private_network_access (None | PrivateNetworkAccess | Omit):
    """

    allowed_hosts: list[str] | Omit | None = OMIT
    extensions: RunConfigurationOutputExtensions | Omit = OMIT
    private_network_access: PrivateNetworkAccess | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        allowed_hosts: list[str] | Omit | None
        if isinstance(self.allowed_hosts, Omit):
            allowed_hosts = OMIT
        elif isinstance(self.allowed_hosts, list):
            allowed_hosts = self.allowed_hosts

        else:
            allowed_hosts = self.allowed_hosts

        extensions: dict[str, Any] | Omit = OMIT
        if not isinstance(self.extensions, Omit):
            extensions = self.extensions.to_dict()

        private_network_access: str | Omit | None
        if isinstance(self.private_network_access, Omit):
            private_network_access = OMIT
        elif isinstance(self.private_network_access, PrivateNetworkAccess):
            private_network_access = self.private_network_access.value
        else:
            private_network_access = self.private_network_access

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if allowed_hosts is not OMIT:
            field_dict["allowed_hosts"] = allowed_hosts
        if extensions is not OMIT:
            field_dict["extensions"] = extensions
        if private_network_access is not OMIT:
            field_dict["private_network_access"] = private_network_access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_configuration_output_extensions import RunConfigurationOutputExtensions

        d = dict(src_dict)

        def _parse_allowed_hosts(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, list):
                raise ValueError("Value does not match its Service union branch")
            allowed_hosts_type_0 = cast(list[str], data)

            return allowed_hosts_type_0

        allowed_hosts = _parse_allowed_hosts(d.pop("allowed_hosts", OMIT))

        _extensions = d.pop("extensions", OMIT)
        extensions: RunConfigurationOutputExtensions | Omit
        if isinstance(_extensions, Omit):
            extensions = OMIT
        else:
            extensions = RunConfigurationOutputExtensions.from_dict(_extensions)

        def _parse_private_network_access(data: object) -> PrivateNetworkAccess | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            private_network_access_type_0 = PrivateNetworkAccess(data)

            return private_network_access_type_0

        private_network_access = _parse_private_network_access(d.pop("private_network_access", OMIT))

        run_configuration_output = cls(
            allowed_hosts=allowed_hosts,
            extensions=extensions,
            private_network_access=private_network_access,
        )

        return run_configuration_output
