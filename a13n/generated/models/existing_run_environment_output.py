from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.environment_permission_set_output import EnvironmentPermissionSetOutput
    from ..models.session_configuration import SessionConfiguration


T = TypeVar("T", bound="ExistingRunEnvironmentOutput")


@_attrs_define(repr=False)
class ExistingRunEnvironmentOutput:
    """Use this exact primary instance for the Run; absence never triggers allocation.

    Attributes:
        environment_id (str):
        mode (Literal['existing']):
        permission_ceiling (EnvironmentPermissionSetOutput | Omit):
        session_binding (str | Omit):
        session_configuration (None | SessionConfiguration | Omit):
        working_directory (None | str | Omit):
    """

    environment_id: str
    mode: Literal["existing"]
    permission_ceiling: EnvironmentPermissionSetOutput | Omit = OMIT
    session_binding: str | Omit = OMIT
    session_configuration: SessionConfiguration | Omit | None = OMIT
    working_directory: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.session_configuration import SessionConfiguration

        environment_id = self.environment_id

        mode = self.mode

        permission_ceiling: dict[str, Any] | Omit = OMIT
        if not isinstance(self.permission_ceiling, Omit):
            permission_ceiling = self.permission_ceiling.to_dict()

        session_binding = self.session_binding

        session_configuration: dict[str, Any] | Omit | None
        if isinstance(self.session_configuration, Omit):
            session_configuration = OMIT
        elif isinstance(self.session_configuration, SessionConfiguration):
            session_configuration = self.session_configuration.to_dict()
        else:
            session_configuration = self.session_configuration

        working_directory: str | Omit | None
        if isinstance(self.working_directory, Omit):
            working_directory = OMIT
        else:
            working_directory = self.working_directory

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "mode": mode,
            }
        )
        if permission_ceiling is not OMIT:
            field_dict["permission_ceiling"] = permission_ceiling
        if session_binding is not OMIT:
            field_dict["session_binding"] = session_binding
        if session_configuration is not OMIT:
            field_dict["session_configuration"] = session_configuration
        if working_directory is not OMIT:
            field_dict["working_directory"] = working_directory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_permission_set_output import EnvironmentPermissionSetOutput
        from ..models.session_configuration import SessionConfiguration

        d = dict(src_dict)
        environment_id = d.pop("environment_id")

        mode = cast(Literal["existing"], d.pop("mode"))
        if mode != "existing":
            raise ValueError(f"mode must match const 'existing', got '{mode}'")

        _permission_ceiling = d.pop("permission_ceiling", OMIT)
        permission_ceiling: EnvironmentPermissionSetOutput | Omit
        if isinstance(_permission_ceiling, Omit):
            permission_ceiling = OMIT
        else:
            permission_ceiling = EnvironmentPermissionSetOutput.from_dict(_permission_ceiling)

        session_binding = d.pop("session_binding", OMIT)

        def _parse_session_configuration(data: object) -> SessionConfiguration | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_configuration_type_0 = SessionConfiguration.from_dict(data)

                return session_configuration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionConfiguration | Omit | None, data)

        session_configuration = _parse_session_configuration(d.pop("session_configuration", OMIT))

        def _parse_working_directory(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        working_directory = _parse_working_directory(d.pop("working_directory", OMIT))

        existing_run_environment_output = cls(
            environment_id=environment_id,
            mode=mode,
            permission_ceiling=permission_ceiling,
            session_binding=session_binding,
            session_configuration=session_configuration,
            working_directory=working_directory,
        )

        return existing_run_environment_output
