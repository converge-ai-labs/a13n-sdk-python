from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.egress_mode import EgressMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.disabled_sandbox import DisabledSandbox
    from ..models.egress_configuration import EgressConfiguration
    from ..models.filesystem_sandbox import FilesystemSandbox
    from ..models.native_isolation import NativeIsolation
    from ..models.restricted_sandbox import RestrictedSandbox
    from ..models.session_lifecycle_policy import SessionLifecyclePolicy
    from ..models.vm_isolation import VmIsolation


T = TypeVar("T", bound="SessionConfiguration")


@_attrs_define(repr=False)
class SessionConfiguration:
    """Tenant-authored Session policy; Service credentials are not process-environment references.

    Attributes:
        commands (bool | None | Omit):
        egress (EgressConfiguration | None | Omit):
        egress_mode (EgressMode | None | Omit):
        isolation (NativeIsolation | None | Omit | VmIsolation):
        lifecycle (None | SessionLifecyclePolicy | Omit):
        sandbox (DisabledSandbox | FilesystemSandbox | None | RestrictedSandbox | Omit):
        working_directory (None | str | Omit):
    """

    commands: bool | Omit | None = OMIT
    egress: EgressConfiguration | Omit | None = OMIT
    egress_mode: EgressMode | Omit | None = OMIT
    isolation: NativeIsolation | Omit | VmIsolation | None = OMIT
    lifecycle: SessionLifecyclePolicy | Omit | None = OMIT
    sandbox: DisabledSandbox | FilesystemSandbox | RestrictedSandbox | Omit | None = OMIT
    working_directory: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.disabled_sandbox import DisabledSandbox
        from ..models.egress_configuration import EgressConfiguration
        from ..models.filesystem_sandbox import FilesystemSandbox
        from ..models.native_isolation import NativeIsolation
        from ..models.restricted_sandbox import RestrictedSandbox
        from ..models.session_lifecycle_policy import SessionLifecyclePolicy
        from ..models.vm_isolation import VmIsolation

        commands: bool | Omit | None
        if isinstance(self.commands, Omit):
            commands = OMIT
        else:
            commands = self.commands

        egress: dict[str, Any] | Omit | None
        if isinstance(self.egress, Omit):
            egress = OMIT
        elif isinstance(self.egress, EgressConfiguration):
            egress = self.egress.to_dict()
        else:
            egress = self.egress

        egress_mode: str | Omit | None
        if isinstance(self.egress_mode, Omit):
            egress_mode = OMIT
        elif isinstance(self.egress_mode, EgressMode):
            egress_mode = self.egress_mode.value
        else:
            egress_mode = self.egress_mode

        isolation: dict[str, Any] | Omit | None
        if isinstance(self.isolation, Omit):
            isolation = OMIT
        elif isinstance(self.isolation, NativeIsolation):
            isolation = self.isolation.to_dict()
        elif isinstance(self.isolation, VmIsolation):
            isolation = self.isolation.to_dict()
        else:
            isolation = self.isolation

        lifecycle: dict[str, Any] | Omit | None
        if isinstance(self.lifecycle, Omit):
            lifecycle = OMIT
        elif isinstance(self.lifecycle, SessionLifecyclePolicy):
            lifecycle = self.lifecycle.to_dict()
        else:
            lifecycle = self.lifecycle

        sandbox: dict[str, Any] | Omit | None
        if isinstance(self.sandbox, Omit):
            sandbox = OMIT
        elif isinstance(self.sandbox, DisabledSandbox):
            sandbox = self.sandbox.to_dict()
        elif isinstance(self.sandbox, RestrictedSandbox):
            sandbox = self.sandbox.to_dict()
        elif isinstance(self.sandbox, FilesystemSandbox):
            sandbox = self.sandbox.to_dict()
        else:
            sandbox = self.sandbox

        working_directory: str | Omit | None
        if isinstance(self.working_directory, Omit):
            working_directory = OMIT
        else:
            working_directory = self.working_directory

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if commands is not OMIT:
            field_dict["commands"] = commands
        if egress is not OMIT:
            field_dict["egress"] = egress
        if egress_mode is not OMIT:
            field_dict["egress_mode"] = egress_mode
        if isolation is not OMIT:
            field_dict["isolation"] = isolation
        if lifecycle is not OMIT:
            field_dict["lifecycle"] = lifecycle
        if sandbox is not OMIT:
            field_dict["sandbox"] = sandbox
        if working_directory is not OMIT:
            field_dict["working_directory"] = working_directory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.disabled_sandbox import DisabledSandbox
        from ..models.egress_configuration import EgressConfiguration
        from ..models.filesystem_sandbox import FilesystemSandbox
        from ..models.native_isolation import NativeIsolation
        from ..models.restricted_sandbox import RestrictedSandbox
        from ..models.session_lifecycle_policy import SessionLifecyclePolicy
        from ..models.vm_isolation import VmIsolation

        d = dict(src_dict)

        def _parse_commands(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        commands = _parse_commands(d.pop("commands", OMIT))

        def _parse_egress(data: object) -> EgressConfiguration | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                egress_type_0 = EgressConfiguration.from_dict(data)

                return egress_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EgressConfiguration | Omit | None, data)

        egress = _parse_egress(d.pop("egress", OMIT))

        def _parse_egress_mode(data: object) -> EgressMode | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                egress_mode_type_0 = EgressMode(data)

                return egress_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EgressMode | Omit | None, data)

        egress_mode = _parse_egress_mode(d.pop("egress_mode", OMIT))

        def _parse_isolation(data: object) -> NativeIsolation | Omit | VmIsolation | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_session_isolation_type_0 = NativeIsolation.from_dict(data)

                return componentsschemas_session_isolation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_session_isolation_type_1 = VmIsolation.from_dict(data)

                return componentsschemas_session_isolation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NativeIsolation | Omit | VmIsolation | None, data)

        isolation = _parse_isolation(d.pop("isolation", OMIT))

        def _parse_lifecycle(data: object) -> SessionLifecyclePolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lifecycle_type_0 = SessionLifecyclePolicy.from_dict(data)

                return lifecycle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionLifecyclePolicy | Omit | None, data)

        lifecycle = _parse_lifecycle(d.pop("lifecycle", OMIT))

        def _parse_sandbox(data: object) -> DisabledSandbox | FilesystemSandbox | RestrictedSandbox | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sandbox_policy_type_0 = DisabledSandbox.from_dict(data)

                return componentsschemas_sandbox_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sandbox_policy_type_1 = RestrictedSandbox.from_dict(data)

                return componentsschemas_sandbox_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sandbox_policy_type_2 = FilesystemSandbox.from_dict(data)

                return componentsschemas_sandbox_policy_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DisabledSandbox | FilesystemSandbox | RestrictedSandbox | Omit | None, data)

        sandbox = _parse_sandbox(d.pop("sandbox", OMIT))

        def _parse_working_directory(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        working_directory = _parse_working_directory(d.pop("working_directory", OMIT))

        session_configuration = cls(
            commands=commands,
            egress=egress,
            egress_mode=egress_mode,
            isolation=isolation,
            lifecycle=lifecycle,
            sandbox=sandbox,
            working_directory=working_directory,
        )

        return session_configuration
