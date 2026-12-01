from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.operating_system import OperatingSystem
from ..types import OMIT, Omit

T = TypeVar("T", bound="SystemInfo")


@_attrs_define(repr=False)
class SystemInfo:
    """
    Attributes:
        os (OperatingSystem):
        architecture (None | str | Omit):
        cpu_model (None | str | Omit):
        kernel_version (None | str | Omit):
        os_version (None | str | Omit):
    """

    os: OperatingSystem
    architecture: str | Omit | None = OMIT
    cpu_model: str | Omit | None = OMIT
    kernel_version: str | Omit | None = OMIT
    os_version: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        os = self.os.value

        architecture: str | Omit | None
        if isinstance(self.architecture, Omit):
            architecture = OMIT
        else:
            architecture = self.architecture

        cpu_model: str | Omit | None
        if isinstance(self.cpu_model, Omit):
            cpu_model = OMIT
        else:
            cpu_model = self.cpu_model

        kernel_version: str | Omit | None
        if isinstance(self.kernel_version, Omit):
            kernel_version = OMIT
        else:
            kernel_version = self.kernel_version

        os_version: str | Omit | None
        if isinstance(self.os_version, Omit):
            os_version = OMIT
        else:
            os_version = self.os_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "os": os,
            }
        )
        if architecture is not OMIT:
            field_dict["architecture"] = architecture
        if cpu_model is not OMIT:
            field_dict["cpu_model"] = cpu_model
        if kernel_version is not OMIT:
            field_dict["kernel_version"] = kernel_version
        if os_version is not OMIT:
            field_dict["os_version"] = os_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        os = OperatingSystem(d.pop("os"))

        def _parse_architecture(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        architecture = _parse_architecture(d.pop("architecture", OMIT))

        def _parse_cpu_model(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        cpu_model = _parse_cpu_model(d.pop("cpu_model", OMIT))

        def _parse_kernel_version(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        kernel_version = _parse_kernel_version(d.pop("kernel_version", OMIT))

        def _parse_os_version(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        os_version = _parse_os_version(d.pop("os_version", OMIT))

        system_info = cls(
            os=os,
            architecture=architecture,
            cpu_model=cpu_model,
            kernel_version=kernel_version,
            os_version=os_version,
        )

        return system_info
