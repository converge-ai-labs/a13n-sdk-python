from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.environment_permission_set_output import EnvironmentPermissionSetOutput
    from ..models.session_configuration import SessionConfiguration


T = TypeVar("T", bound="EnvironmentMount")


@_attrs_define(repr=False)
class EnvironmentMount:
    """
    Attributes:
        environment_id (str):
        name (str):
        permission_ceiling (EnvironmentPermissionSetOutput | Omit):
        session_binding (str | Omit):
        session_configuration (SessionConfiguration | Omit): Tenant-authored Session policy; Service credentials are
            not process-environment references.
        session_version (int | Omit):
        working_directory (None | str | Omit):
    """

    environment_id: str
    name: str
    permission_ceiling: EnvironmentPermissionSetOutput | Omit = OMIT
    session_binding: str | Omit = OMIT
    session_configuration: SessionConfiguration | Omit = OMIT
    session_version: int | Omit = OMIT
    working_directory: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        environment_id = self.environment_id

        name = self.name

        permission_ceiling: dict[str, Any] | Omit = OMIT
        if not isinstance(self.permission_ceiling, Omit):
            permission_ceiling = self.permission_ceiling.to_dict()

        session_binding = self.session_binding

        session_configuration: dict[str, Any] | Omit = OMIT
        if not isinstance(self.session_configuration, Omit):
            session_configuration = self.session_configuration.to_dict()

        session_version = self.session_version

        working_directory: str | Omit | None
        if isinstance(self.working_directory, Omit):
            working_directory = OMIT
        else:
            working_directory = self.working_directory

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "name": name,
            }
        )
        if permission_ceiling is not OMIT:
            field_dict["permission_ceiling"] = permission_ceiling
        if session_binding is not OMIT:
            field_dict["session_binding"] = session_binding
        if session_configuration is not OMIT:
            field_dict["session_configuration"] = session_configuration
        if session_version is not OMIT:
            field_dict["session_version"] = session_version
        if working_directory is not OMIT:
            field_dict["working_directory"] = working_directory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_permission_set_output import EnvironmentPermissionSetOutput
        from ..models.session_configuration import SessionConfiguration

        d = dict(src_dict)
        environment_id = d.pop("environment_id")

        name = d.pop("name")

        _permission_ceiling = d.pop("permission_ceiling", OMIT)
        permission_ceiling: EnvironmentPermissionSetOutput | Omit
        if isinstance(_permission_ceiling, Omit):
            permission_ceiling = OMIT
        else:
            permission_ceiling = EnvironmentPermissionSetOutput.from_dict(_permission_ceiling)

        session_binding = d.pop("session_binding", OMIT)

        _session_configuration = d.pop("session_configuration", OMIT)
        session_configuration: SessionConfiguration | Omit
        if isinstance(_session_configuration, Omit):
            session_configuration = OMIT
        else:
            session_configuration = SessionConfiguration.from_dict(_session_configuration)

        session_version = d.pop("session_version", OMIT)

        def _parse_working_directory(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        working_directory = _parse_working_directory(d.pop("working_directory", OMIT))

        environment_mount = cls(
            environment_id=environment_id,
            name=name,
            permission_ceiling=permission_ceiling,
            session_binding=session_binding,
            session_configuration=session_configuration,
            session_version=session_version,
            working_directory=working_directory,
        )

        return environment_mount
