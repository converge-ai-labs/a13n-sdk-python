from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.idle_policy import IdlePolicy
    from ..models.inline_environment_create_metrics_labels import InlineEnvironmentCreateMetricsLabels
    from ..models.inline_environment_create_recipe import InlineEnvironmentCreateRecipe
    from ..models.reclamation import Reclamation


T = TypeVar("T", bound="InlineEnvironmentCreate")


@_attrs_define(repr=False)
class InlineEnvironmentCreate:
    """A workspace-managed instance configured directly against a provider.

    Attributes:
        name (str):
        provider_id (str):
        idle_policy (IdlePolicy | None | Omit):
        metrics_data_source_id (None | str | Omit):
        metrics_labels (InlineEnvironmentCreateMetricsLabels | Omit):
        recipe (InlineEnvironmentCreateRecipe | Omit):
        reclamation (None | Reclamation | Omit):
    """

    name: str
    provider_id: str
    idle_policy: IdlePolicy | Omit | None = OMIT
    metrics_data_source_id: str | Omit | None = OMIT
    metrics_labels: InlineEnvironmentCreateMetricsLabels | Omit = OMIT
    recipe: InlineEnvironmentCreateRecipe | Omit = OMIT
    reclamation: Reclamation | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        name = self.name

        provider_id = self.provider_id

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

        recipe: dict[str, Any] | Omit = OMIT
        if not isinstance(self.recipe, Omit):
            recipe = self.recipe.to_dict()

        reclamation: dict[str, Any] | Omit | None
        if isinstance(self.reclamation, Omit):
            reclamation = OMIT
        elif isinstance(self.reclamation, Reclamation):
            reclamation = self.reclamation.to_dict()
        else:
            reclamation = self.reclamation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "provider_id": provider_id,
            }
        )
        if idle_policy is not OMIT:
            field_dict["idle_policy"] = idle_policy
        if metrics_data_source_id is not OMIT:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if metrics_labels is not OMIT:
            field_dict["metrics_labels"] = metrics_labels
        if recipe is not OMIT:
            field_dict["recipe"] = recipe
        if reclamation is not OMIT:
            field_dict["reclamation"] = reclamation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.idle_policy import IdlePolicy
        from ..models.inline_environment_create_metrics_labels import (
            InlineEnvironmentCreateMetricsLabels,
        )
        from ..models.inline_environment_create_recipe import InlineEnvironmentCreateRecipe
        from ..models.reclamation import Reclamation

        d = dict(src_dict)
        name = d.pop("name")

        provider_id = d.pop("provider_id")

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
        metrics_labels: InlineEnvironmentCreateMetricsLabels | Omit
        if isinstance(_metrics_labels, Omit):
            metrics_labels = OMIT
        else:
            metrics_labels = InlineEnvironmentCreateMetricsLabels.from_dict(_metrics_labels)

        _recipe = d.pop("recipe", OMIT)
        recipe: InlineEnvironmentCreateRecipe | Omit
        if isinstance(_recipe, Omit):
            recipe = OMIT
        else:
            recipe = InlineEnvironmentCreateRecipe.from_dict(_recipe)

        def _parse_reclamation(data: object) -> Reclamation | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reclamation_type_0 = Reclamation.from_dict(data)

                return reclamation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Reclamation | Omit | None, data)

        reclamation = _parse_reclamation(d.pop("reclamation", OMIT))

        inline_environment_create = cls(
            name=name,
            provider_id=provider_id,
            idle_policy=idle_policy,
            metrics_data_source_id=metrics_data_source_id,
            metrics_labels=metrics_labels,
            recipe=recipe,
            reclamation=reclamation,
        )

        return inline_environment_create
