from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_view_desktop_preview import EnvironmentViewDesktopPreview
from ..models.environment_view_kind import EnvironmentViewKind
from ..models.environment_view_provider_availability import EnvironmentViewProviderAvailability
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.client_connection_observation import ClientConnectionObservation
    from ..models.environment_failure import EnvironmentFailure
    from ..models.environment_state import EnvironmentState
    from ..models.environment_view_metrics_labels import EnvironmentViewMetricsLabels
    from ..models.idle_policy import IdlePolicy
    from ..models.metrics_application import MetricsApplication
    from ..models.reclamation import Reclamation


T = TypeVar("T", bound="EnvironmentView")


@_attrs_define(repr=False)
class EnvironmentView:
    """
    Attributes:
        created_at (datetime.datetime):
        created_by_id (str):
        device_id (None | str):
        endpoint (None | str):
        failure (EnvironmentFailure | None):
        id (str):
        kind (EnvironmentViewKind):
        last_used_at (datetime.datetime | None):
        name (str):
        operation_id (None | str):
        operation_started_at (datetime.datetime | None):
        organization_id (str):
        owner_principal_id (None | str):
        provider_id (None | str):
        status (str):
        template_id (None | str):
        updated_at (datetime.datetime):
        version (int):
        workspace_id (str):
        app_id (None | str | Omit):
        client_connection (ClientConnectionObservation | None | Omit):
        debug_hold_until (datetime.datetime | None | Omit):
        desktop_preview (EnvironmentViewDesktopPreview | Omit):
        idle_policy (IdlePolicy | None | Omit):
        metrics_application (MetricsApplication | None | Omit):
        metrics_data_source_id (None | str | Omit):
        metrics_labels (EnvironmentViewMetricsLabels | Omit):
        preparation_deadline (datetime.datetime | None | Omit):
        preparation_failed_at (datetime.datetime | None | Omit):
        provider_availability (EnvironmentViewProviderAvailability | Omit):
        reclamation (None | Reclamation | Omit):
        retirement_state (EnvironmentState | None | Omit):
        supports_destroy (bool | Omit):
        supports_stop (bool | Omit):
    """

    created_at: datetime.datetime
    created_by_id: str
    device_id: str | None
    endpoint: str | None
    failure: EnvironmentFailure | None
    id: str
    kind: EnvironmentViewKind
    last_used_at: datetime.datetime | None
    name: str
    operation_id: str | None
    operation_started_at: datetime.datetime | None
    organization_id: str
    owner_principal_id: str | None
    provider_id: str | None
    status: str
    template_id: str | None
    updated_at: datetime.datetime
    version: int
    workspace_id: str
    app_id: str | Omit | None = OMIT
    client_connection: ClientConnectionObservation | Omit | None = OMIT
    debug_hold_until: datetime.datetime | Omit | None = OMIT
    desktop_preview: EnvironmentViewDesktopPreview | Omit = OMIT
    idle_policy: IdlePolicy | Omit | None = OMIT
    metrics_application: MetricsApplication | Omit | None = OMIT
    metrics_data_source_id: str | Omit | None = OMIT
    metrics_labels: EnvironmentViewMetricsLabels | Omit = OMIT
    preparation_deadline: datetime.datetime | Omit | None = OMIT
    preparation_failed_at: datetime.datetime | Omit | None = OMIT
    provider_availability: EnvironmentViewProviderAvailability | Omit = OMIT
    reclamation: Reclamation | Omit | None = OMIT
    retirement_state: EnvironmentState | Omit | None = OMIT
    supports_destroy: bool | Omit = OMIT
    supports_stop: bool | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.client_connection_observation import ClientConnectionObservation
        from ..models.environment_failure import EnvironmentFailure
        from ..models.environment_state import EnvironmentState
        from ..models.idle_policy import IdlePolicy
        from ..models.metrics_application import MetricsApplication
        from ..models.reclamation import Reclamation

        created_at = self.created_at.isoformat()

        created_by_id = self.created_by_id

        device_id: str | None
        device_id = self.device_id

        endpoint: str | None
        endpoint = self.endpoint

        failure: dict[str, Any] | None
        if isinstance(self.failure, EnvironmentFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        id = self.id

        kind = self.kind.value

        last_used_at: str | None
        if isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        name = self.name

        operation_id: str | None
        operation_id = self.operation_id

        operation_started_at: str | None
        if isinstance(self.operation_started_at, datetime.datetime):
            operation_started_at = self.operation_started_at.isoformat()
        else:
            operation_started_at = self.operation_started_at

        organization_id = self.organization_id

        owner_principal_id: str | None
        owner_principal_id = self.owner_principal_id

        provider_id: str | None
        provider_id = self.provider_id

        status = self.status

        template_id: str | None
        template_id = self.template_id

        updated_at = self.updated_at.isoformat()

        version = self.version

        workspace_id = self.workspace_id

        app_id: str | Omit | None
        if isinstance(self.app_id, Omit):
            app_id = OMIT
        else:
            app_id = self.app_id

        client_connection: dict[str, Any] | Omit | None
        if isinstance(self.client_connection, Omit):
            client_connection = OMIT
        elif isinstance(self.client_connection, ClientConnectionObservation):
            client_connection = self.client_connection.to_dict()
        else:
            client_connection = self.client_connection

        debug_hold_until: str | Omit | None
        if isinstance(self.debug_hold_until, Omit):
            debug_hold_until = OMIT
        elif isinstance(self.debug_hold_until, datetime.datetime):
            debug_hold_until = self.debug_hold_until.isoformat()
        else:
            debug_hold_until = self.debug_hold_until

        desktop_preview: str | Omit = OMIT
        if not isinstance(self.desktop_preview, Omit):
            desktop_preview = self.desktop_preview.value

        idle_policy: dict[str, Any] | Omit | None
        if isinstance(self.idle_policy, Omit):
            idle_policy = OMIT
        elif isinstance(self.idle_policy, IdlePolicy):
            idle_policy = self.idle_policy.to_dict()
        else:
            idle_policy = self.idle_policy

        metrics_application: dict[str, Any] | Omit | None
        if isinstance(self.metrics_application, Omit):
            metrics_application = OMIT
        elif isinstance(self.metrics_application, MetricsApplication):
            metrics_application = self.metrics_application.to_dict()
        else:
            metrics_application = self.metrics_application

        metrics_data_source_id: str | Omit | None
        if isinstance(self.metrics_data_source_id, Omit):
            metrics_data_source_id = OMIT
        else:
            metrics_data_source_id = self.metrics_data_source_id

        metrics_labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.metrics_labels, Omit):
            metrics_labels = self.metrics_labels.to_dict()

        preparation_deadline: str | Omit | None
        if isinstance(self.preparation_deadline, Omit):
            preparation_deadline = OMIT
        elif isinstance(self.preparation_deadline, datetime.datetime):
            preparation_deadline = self.preparation_deadline.isoformat()
        else:
            preparation_deadline = self.preparation_deadline

        preparation_failed_at: str | Omit | None
        if isinstance(self.preparation_failed_at, Omit):
            preparation_failed_at = OMIT
        elif isinstance(self.preparation_failed_at, datetime.datetime):
            preparation_failed_at = self.preparation_failed_at.isoformat()
        else:
            preparation_failed_at = self.preparation_failed_at

        provider_availability: str | Omit = OMIT
        if not isinstance(self.provider_availability, Omit):
            provider_availability = self.provider_availability.value

        reclamation: dict[str, Any] | Omit | None
        if isinstance(self.reclamation, Omit):
            reclamation = OMIT
        elif isinstance(self.reclamation, Reclamation):
            reclamation = self.reclamation.to_dict()
        else:
            reclamation = self.reclamation

        retirement_state: dict[str, Any] | Omit | None
        if isinstance(self.retirement_state, Omit):
            retirement_state = OMIT
        elif isinstance(self.retirement_state, EnvironmentState):
            retirement_state = self.retirement_state.to_dict()
        else:
            retirement_state = self.retirement_state

        supports_destroy = self.supports_destroy

        supports_stop = self.supports_stop

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "created_by_id": created_by_id,
                "device_id": device_id,
                "endpoint": endpoint,
                "failure": failure,
                "id": id,
                "kind": kind,
                "last_used_at": last_used_at,
                "name": name,
                "operation_id": operation_id,
                "operation_started_at": operation_started_at,
                "organization_id": organization_id,
                "owner_principal_id": owner_principal_id,
                "provider_id": provider_id,
                "status": status,
                "template_id": template_id,
                "updated_at": updated_at,
                "version": version,
                "workspace_id": workspace_id,
            }
        )
        if app_id is not OMIT:
            field_dict["app_id"] = app_id
        if client_connection is not OMIT:
            field_dict["client_connection"] = client_connection
        if debug_hold_until is not OMIT:
            field_dict["debug_hold_until"] = debug_hold_until
        if desktop_preview is not OMIT:
            field_dict["desktop_preview"] = desktop_preview
        if idle_policy is not OMIT:
            field_dict["idle_policy"] = idle_policy
        if metrics_application is not OMIT:
            field_dict["metrics_application"] = metrics_application
        if metrics_data_source_id is not OMIT:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if metrics_labels is not OMIT:
            field_dict["metrics_labels"] = metrics_labels
        if preparation_deadline is not OMIT:
            field_dict["preparation_deadline"] = preparation_deadline
        if preparation_failed_at is not OMIT:
            field_dict["preparation_failed_at"] = preparation_failed_at
        if provider_availability is not OMIT:
            field_dict["provider_availability"] = provider_availability
        if reclamation is not OMIT:
            field_dict["reclamation"] = reclamation
        if retirement_state is not OMIT:
            field_dict["retirement_state"] = retirement_state
        if supports_destroy is not OMIT:
            field_dict["supports_destroy"] = supports_destroy
        if supports_stop is not OMIT:
            field_dict["supports_stop"] = supports_stop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.client_connection_observation import ClientConnectionObservation
        from ..models.environment_failure import EnvironmentFailure
        from ..models.environment_state import EnvironmentState
        from ..models.environment_view_metrics_labels import EnvironmentViewMetricsLabels
        from ..models.idle_policy import IdlePolicy
        from ..models.metrics_application import MetricsApplication
        from ..models.reclamation import Reclamation

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_id = d.pop("created_by_id")

        def _parse_device_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        device_id = _parse_device_id(d.pop("device_id"))

        def _parse_endpoint(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        endpoint = _parse_endpoint(d.pop("endpoint"))

        def _parse_failure(data: object) -> EnvironmentFailure | None:
            if data is None:
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            failure_type_0 = EnvironmentFailure.from_dict(data)

            return failure_type_0

        failure = _parse_failure(d.pop("failure"))

        id = d.pop("id")

        kind = EnvironmentViewKind(d.pop("kind"))

        def _parse_last_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            last_used_at_type_0 = datetime.datetime.fromisoformat(data)

            return last_used_at_type_0

        last_used_at = _parse_last_used_at(d.pop("last_used_at"))

        name = d.pop("name")

        def _parse_operation_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        operation_id = _parse_operation_id(d.pop("operation_id"))

        def _parse_operation_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            operation_started_at_type_0 = datetime.datetime.fromisoformat(data)

            return operation_started_at_type_0

        operation_started_at = _parse_operation_started_at(d.pop("operation_started_at"))

        organization_id = d.pop("organization_id")

        def _parse_owner_principal_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        owner_principal_id = _parse_owner_principal_id(d.pop("owner_principal_id"))

        def _parse_provider_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        provider_id = _parse_provider_id(d.pop("provider_id"))

        status = d.pop("status")

        def _parse_template_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        template_id = _parse_template_id(d.pop("template_id"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        workspace_id = d.pop("workspace_id")

        def _parse_app_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        app_id = _parse_app_id(d.pop("app_id", OMIT))

        def _parse_client_connection(data: object) -> ClientConnectionObservation | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            client_connection_type_0 = ClientConnectionObservation.from_dict(data)

            return client_connection_type_0

        client_connection = _parse_client_connection(d.pop("client_connection", OMIT))

        def _parse_debug_hold_until(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            debug_hold_until_type_0 = datetime.datetime.fromisoformat(data)

            return debug_hold_until_type_0

        debug_hold_until = _parse_debug_hold_until(d.pop("debug_hold_until", OMIT))

        _desktop_preview = d.pop("desktop_preview", OMIT)
        desktop_preview: EnvironmentViewDesktopPreview | Omit
        if isinstance(_desktop_preview, Omit):
            desktop_preview = OMIT
        else:
            desktop_preview = EnvironmentViewDesktopPreview(_desktop_preview)

        def _parse_idle_policy(data: object) -> IdlePolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            idle_policy_type_0 = IdlePolicy.from_dict(data)

            return idle_policy_type_0

        idle_policy = _parse_idle_policy(d.pop("idle_policy", OMIT))

        def _parse_metrics_application(data: object) -> MetricsApplication | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            metrics_application_type_0 = MetricsApplication.from_dict(data)

            return metrics_application_type_0

        metrics_application = _parse_metrics_application(d.pop("metrics_application", OMIT))

        def _parse_metrics_data_source_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        metrics_data_source_id = _parse_metrics_data_source_id(d.pop("metrics_data_source_id", OMIT))

        _metrics_labels = d.pop("metrics_labels", OMIT)
        metrics_labels: EnvironmentViewMetricsLabels | Omit
        if isinstance(_metrics_labels, Omit):
            metrics_labels = OMIT
        else:
            metrics_labels = EnvironmentViewMetricsLabels.from_dict(_metrics_labels)

        def _parse_preparation_deadline(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            preparation_deadline_type_0 = datetime.datetime.fromisoformat(data)

            return preparation_deadline_type_0

        preparation_deadline = _parse_preparation_deadline(d.pop("preparation_deadline", OMIT))

        def _parse_preparation_failed_at(data: object) -> datetime.datetime | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            preparation_failed_at_type_0 = datetime.datetime.fromisoformat(data)

            return preparation_failed_at_type_0

        preparation_failed_at = _parse_preparation_failed_at(d.pop("preparation_failed_at", OMIT))

        _provider_availability = d.pop("provider_availability", OMIT)
        provider_availability: EnvironmentViewProviderAvailability | Omit
        if isinstance(_provider_availability, Omit):
            provider_availability = OMIT
        else:
            provider_availability = EnvironmentViewProviderAvailability(_provider_availability)

        def _parse_reclamation(data: object) -> Reclamation | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            reclamation_type_0 = Reclamation.from_dict(data)

            return reclamation_type_0

        reclamation = _parse_reclamation(d.pop("reclamation", OMIT))

        def _parse_retirement_state(data: object) -> EnvironmentState | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            retirement_state_type_0 = EnvironmentState.from_dict(data)

            return retirement_state_type_0

        retirement_state = _parse_retirement_state(d.pop("retirement_state", OMIT))

        supports_destroy = d.pop("supports_destroy", OMIT)

        supports_stop = d.pop("supports_stop", OMIT)

        environment_view = cls(
            created_at=created_at,
            created_by_id=created_by_id,
            device_id=device_id,
            endpoint=endpoint,
            failure=failure,
            id=id,
            kind=kind,
            last_used_at=last_used_at,
            name=name,
            operation_id=operation_id,
            operation_started_at=operation_started_at,
            organization_id=organization_id,
            owner_principal_id=owner_principal_id,
            provider_id=provider_id,
            status=status,
            template_id=template_id,
            updated_at=updated_at,
            version=version,
            workspace_id=workspace_id,
            app_id=app_id,
            client_connection=client_connection,
            debug_hold_until=debug_hold_until,
            desktop_preview=desktop_preview,
            idle_policy=idle_policy,
            metrics_application=metrics_application,
            metrics_data_source_id=metrics_data_source_id,
            metrics_labels=metrics_labels,
            preparation_deadline=preparation_deadline,
            preparation_failed_at=preparation_failed_at,
            provider_availability=provider_availability,
            reclamation=reclamation,
            retirement_state=retirement_state,
            supports_destroy=supports_destroy,
            supports_stop=supports_stop,
        )

        environment_view.additional_properties = d
        return environment_view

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
