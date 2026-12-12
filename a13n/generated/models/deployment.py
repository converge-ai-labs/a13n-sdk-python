from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_operation import DeploymentOperation
from ..models.deployment_status import DeploymentStatus
from ..models.deployment_upgrade_target_type_0 import DeploymentUpgradeTargetType0

if TYPE_CHECKING:
    from ..models.deployment_cleanup import DeploymentCleanup


T = TypeVar("T", bound="Deployment")


@_attrs_define(repr=False)
class Deployment:
    """
    Attributes:
        account_id (str):
        attempts (int):
        cancel_requested (bool):
        cleanup (DeploymentCleanup):
        created_at (datetime.datetime):
        due_at (datetime.datetime):
        endpoint (None | str):
        envd_update_available (bool):
        envd_version (None | str):
        error (None | str):
        gateway_revision (int):
        id (str):
        in_flight (bool):
        max_attempts (int):
        name (str):
        operation (DeploymentOperation):
        provider_id (None | str):
        source_image (str):
        stage (str):
        status (DeploymentStatus):
        target_envd_version (None | str):
        target_fingerprint (str): Opaque fingerprint of the current upgrade target.
        target_gateway_revision (int):
        updated_at (datetime.datetime):
        upgrade_target (DeploymentUpgradeTargetType0 | None):
        version (int):
        worker_name (str):
        worker_update_available (bool):
    """

    account_id: str
    attempts: int
    cancel_requested: bool
    cleanup: DeploymentCleanup
    created_at: datetime.datetime
    due_at: datetime.datetime
    endpoint: str | None
    envd_update_available: bool
    envd_version: str | None
    error: str | None
    gateway_revision: int
    id: str
    in_flight: bool
    max_attempts: int
    name: str
    operation: DeploymentOperation
    provider_id: str | None
    source_image: str
    stage: str
    status: DeploymentStatus
    target_envd_version: str | None
    target_fingerprint: str
    target_gateway_revision: int
    updated_at: datetime.datetime
    upgrade_target: DeploymentUpgradeTargetType0 | None
    version: int
    worker_name: str
    worker_update_available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        attempts = self.attempts

        cancel_requested = self.cancel_requested

        cleanup = self.cleanup.to_dict()

        created_at = self.created_at.isoformat()

        due_at = self.due_at.isoformat()

        endpoint: str | None
        endpoint = self.endpoint

        envd_update_available = self.envd_update_available

        envd_version: str | None
        envd_version = self.envd_version

        error: str | None
        error = self.error

        gateway_revision = self.gateway_revision

        id = self.id

        in_flight = self.in_flight

        max_attempts = self.max_attempts

        name = self.name

        operation = self.operation.value

        provider_id: str | None
        provider_id = self.provider_id

        source_image = self.source_image

        stage = self.stage

        status = self.status.value

        target_envd_version: str | None
        target_envd_version = self.target_envd_version

        target_fingerprint = self.target_fingerprint

        target_gateway_revision = self.target_gateway_revision

        updated_at = self.updated_at.isoformat()

        upgrade_target: str | None
        if isinstance(self.upgrade_target, DeploymentUpgradeTargetType0):
            upgrade_target = self.upgrade_target.value
        else:
            upgrade_target = self.upgrade_target

        version = self.version

        worker_name = self.worker_name

        worker_update_available = self.worker_update_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "attempts": attempts,
                "cancel_requested": cancel_requested,
                "cleanup": cleanup,
                "created_at": created_at,
                "due_at": due_at,
                "endpoint": endpoint,
                "envd_update_available": envd_update_available,
                "envd_version": envd_version,
                "error": error,
                "gateway_revision": gateway_revision,
                "id": id,
                "in_flight": in_flight,
                "max_attempts": max_attempts,
                "name": name,
                "operation": operation,
                "provider_id": provider_id,
                "source_image": source_image,
                "stage": stage,
                "status": status,
                "target_envd_version": target_envd_version,
                "target_fingerprint": target_fingerprint,
                "target_gateway_revision": target_gateway_revision,
                "updated_at": updated_at,
                "upgrade_target": upgrade_target,
                "version": version,
                "worker_name": worker_name,
                "worker_update_available": worker_update_available,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_cleanup import DeploymentCleanup

        d = dict(src_dict)
        account_id = d.pop("account_id")

        attempts = d.pop("attempts")

        cancel_requested = d.pop("cancel_requested")

        cleanup = DeploymentCleanup.from_dict(d.pop("cleanup"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        due_at = datetime.datetime.fromisoformat(d.pop("due_at"))

        def _parse_endpoint(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        endpoint = _parse_endpoint(d.pop("endpoint"))

        envd_update_available = d.pop("envd_update_available")

        def _parse_envd_version(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        envd_version = _parse_envd_version(d.pop("envd_version"))

        def _parse_error(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        error = _parse_error(d.pop("error"))

        gateway_revision = d.pop("gateway_revision")

        id = d.pop("id")

        in_flight = d.pop("in_flight")

        max_attempts = d.pop("max_attempts")

        name = d.pop("name")

        operation = DeploymentOperation(d.pop("operation"))

        def _parse_provider_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        provider_id = _parse_provider_id(d.pop("provider_id"))

        source_image = d.pop("source_image")

        stage = d.pop("stage")

        status = DeploymentStatus(d.pop("status"))

        def _parse_target_envd_version(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        target_envd_version = _parse_target_envd_version(d.pop("target_envd_version"))

        target_fingerprint = d.pop("target_fingerprint")

        target_gateway_revision = d.pop("target_gateway_revision")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_upgrade_target(data: object) -> DeploymentUpgradeTargetType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                upgrade_target_type_0 = DeploymentUpgradeTargetType0(data)

                return upgrade_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeploymentUpgradeTargetType0 | None, data)

        upgrade_target = _parse_upgrade_target(d.pop("upgrade_target"))

        version = d.pop("version")

        worker_name = d.pop("worker_name")

        worker_update_available = d.pop("worker_update_available")

        deployment = cls(
            account_id=account_id,
            attempts=attempts,
            cancel_requested=cancel_requested,
            cleanup=cleanup,
            created_at=created_at,
            due_at=due_at,
            endpoint=endpoint,
            envd_update_available=envd_update_available,
            envd_version=envd_version,
            error=error,
            gateway_revision=gateway_revision,
            id=id,
            in_flight=in_flight,
            max_attempts=max_attempts,
            name=name,
            operation=operation,
            provider_id=provider_id,
            source_image=source_image,
            stage=stage,
            status=status,
            target_envd_version=target_envd_version,
            target_fingerprint=target_fingerprint,
            target_gateway_revision=target_gateway_revision,
            updated_at=updated_at,
            upgrade_target=upgrade_target,
            version=version,
            worker_name=worker_name,
            worker_update_available=worker_update_available,
        )

        deployment.additional_properties = d
        return deployment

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

    @property
    def etag(self) -> str:
        return f'"{self.id}:{self.version}"'
