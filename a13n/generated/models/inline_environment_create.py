from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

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
        idle_policy (IdlePolicy | None | Unset):
        metrics_data_source_id (None | str | Unset):
        metrics_labels (InlineEnvironmentCreateMetricsLabels | Unset):
        recipe (InlineEnvironmentCreateRecipe | Unset):
        reclamation (None | Reclamation | Unset):
    """

    name: str
    provider_id: str
    idle_policy: IdlePolicy | Unset | None = UNSET
    metrics_data_source_id: str | Unset | None = UNSET
    metrics_labels: InlineEnvironmentCreateMetricsLabels | Unset = UNSET
    recipe: InlineEnvironmentCreateRecipe | Unset = UNSET
    reclamation: Reclamation | Unset | None = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        name = self.name

        provider_id = self.provider_id

        idle_policy: dict[str, Any] | Unset | None
        if isinstance(self.idle_policy, Unset):
            idle_policy = UNSET
        elif isinstance(self.idle_policy, IdlePolicy):
            idle_policy = self.idle_policy.to_dict()
        else:
            idle_policy = self.idle_policy

        metrics_data_source_id: str | Unset | None
        if isinstance(self.metrics_data_source_id, Unset):
            metrics_data_source_id = UNSET
        else:
            metrics_data_source_id = self.metrics_data_source_id

        metrics_labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics_labels, Unset):
            metrics_labels = self.metrics_labels.to_dict()

        recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipe, Unset):
            recipe = self.recipe.to_dict()

        reclamation: dict[str, Any] | Unset | None
        if isinstance(self.reclamation, Unset):
            reclamation = UNSET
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
        if idle_policy is not UNSET:
            field_dict["idle_policy"] = idle_policy
        if metrics_data_source_id is not UNSET:
            field_dict["metrics_data_source_id"] = metrics_data_source_id
        if metrics_labels is not UNSET:
            field_dict["metrics_labels"] = metrics_labels
        if recipe is not UNSET:
            field_dict["recipe"] = recipe
        if reclamation is not UNSET:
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

        def _parse_idle_policy(data: object) -> IdlePolicy | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                idle_policy_type_0 = IdlePolicy.from_dict(data)

                return idle_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IdlePolicy | Unset | None, data)

        idle_policy = _parse_idle_policy(d.pop("idle_policy", UNSET))

        def _parse_metrics_data_source_id(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        metrics_data_source_id = _parse_metrics_data_source_id(d.pop("metrics_data_source_id", UNSET))

        _metrics_labels = d.pop("metrics_labels", UNSET)
        metrics_labels: InlineEnvironmentCreateMetricsLabels | Unset
        if isinstance(_metrics_labels, Unset):
            metrics_labels = UNSET
        else:
            metrics_labels = InlineEnvironmentCreateMetricsLabels.from_dict(_metrics_labels)

        _recipe = d.pop("recipe", UNSET)
        recipe: InlineEnvironmentCreateRecipe | Unset
        if isinstance(_recipe, Unset):
            recipe = UNSET
        else:
            recipe = InlineEnvironmentCreateRecipe.from_dict(_recipe)

        def _parse_reclamation(data: object) -> Reclamation | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reclamation_type_0 = Reclamation.from_dict(data)

                return reclamation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Reclamation | Unset | None, data)

        reclamation = _parse_reclamation(d.pop("reclamation", UNSET))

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
