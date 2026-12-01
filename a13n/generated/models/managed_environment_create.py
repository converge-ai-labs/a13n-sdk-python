from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.idle_policy import IdlePolicy
    from ..models.managed_environment_create_metrics_labels import ManagedEnvironmentCreateMetricsLabels
    from ..models.recipe_overrides import RecipeOverrides


T = TypeVar("T", bound="ManagedEnvironmentCreate")


@_attrs_define(repr=False)
class ManagedEnvironmentCreate:
    """A workspace-managed sandbox reserved from a template, for threads to mount; maintenance creates it.

    Attributes:
        template_id (str):
        idle_policy (IdlePolicy | None | Omit):
        metrics_data_source_id (None | str | Omit):
        metrics_labels (ManagedEnvironmentCreateMetricsLabels | Omit):
        name (None | str | Omit):
        recipe_overrides (RecipeOverrides | Omit):
    """

    template_id: str
    idle_policy: IdlePolicy | Omit | None = OMIT
    metrics_data_source_id: str | Omit | None = OMIT
    metrics_labels: ManagedEnvironmentCreateMetricsLabels | Omit = OMIT
    name: str | Omit | None = OMIT
    recipe_overrides: RecipeOverrides | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.idle_policy import IdlePolicy

        template_id = self.template_id

        idle_policy: dict[str, Any] | Omit | None
        if isinstance(self.idle_policy, Omit):
            idle_policy = OMIT
        elif isinstance(self.idle_policy, IdlePolicy):
            idle_policy = self.idle_policy.to_dict()
        else:
            idle_policy = self.idle_policy

        metrics_data_source_id: str | Omit | None
        if isinstance(self.metrics_data_source_id, Omit):
            metrics_data_source_id = OMIT
        else:
            metrics_data_source_id = self.metrics_data_source_id

        metrics_labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.metrics_labels, Omit):
            metrics_labels = self.metrics_labels.to_dict()

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        recipe_overrides: dict[str, Any] | Omit = OMIT
        if not isinstance(self.recipe_overrides, Omit):
            recipe_overrides = self.recipe_overrides.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "template_id": template_id,
            }
        )
        if idle_policy is not OMIT:
            field_dict["idle_policy"] = idle_policy
        if metrics_data_source_id is not OMIT:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if metrics_labels is not OMIT:
            field_dict["metrics_labels"] = metrics_labels
        if name is not OMIT:
            field_dict["name"] = name
        if recipe_overrides is not OMIT:
            field_dict["recipe_overrides"] = recipe_overrides

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.idle_policy import IdlePolicy
        from ..models.managed_environment_create_metrics_labels import (
            ManagedEnvironmentCreateMetricsLabels,
        )
        from ..models.recipe_overrides import RecipeOverrides

        d = dict(src_dict)
        template_id = d.pop("template_id")

        def _parse_idle_policy(data: object) -> IdlePolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                idle_policy_type_0 = IdlePolicy.from_dict(data)

                return idle_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IdlePolicy | Omit | None, data)

        idle_policy = _parse_idle_policy(d.pop("idle_policy", OMIT))

        def _parse_metrics_data_source_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        metrics_data_source_id = _parse_metrics_data_source_id(d.pop("metrics_data_source_id", OMIT))

        _metrics_labels = d.pop("metrics_labels", OMIT)
        metrics_labels: ManagedEnvironmentCreateMetricsLabels | Omit
        if isinstance(_metrics_labels, Omit):
            metrics_labels = OMIT
        else:
            metrics_labels = ManagedEnvironmentCreateMetricsLabels.from_dict(_metrics_labels)

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        _recipe_overrides = d.pop("recipe_overrides", OMIT)
        recipe_overrides: RecipeOverrides | Omit
        if isinstance(_recipe_overrides, Omit):
            recipe_overrides = OMIT
        else:
            recipe_overrides = RecipeOverrides.from_dict(_recipe_overrides)

        managed_environment_create = cls(
            template_id=template_id,
            idle_policy=idle_policy,
            metrics_data_source_id=metrics_data_source_id,
            metrics_labels=metrics_labels,
            name=name,
            recipe_overrides=recipe_overrides,
        )

        return managed_environment_create
