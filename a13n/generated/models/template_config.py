from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.reclamation import Reclamation
    from ..models.template_config_recipe import TemplateConfigRecipe


T = TypeVar("T", bound="TemplateConfig")


@_attrs_define(repr=False)
class TemplateConfig:
    """
    Attributes:
        delete_after_seconds (int | None | Omit):
        recipe (TemplateConfigRecipe | Omit):
        reclamation (None | Reclamation | Omit):
        stop_after_seconds (int | None | Omit):
    """

    delete_after_seconds: int | Omit | None = OMIT
    recipe: TemplateConfigRecipe | Omit = OMIT
    reclamation: Reclamation | Omit | None = OMIT
    stop_after_seconds: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.reclamation import Reclamation

        delete_after_seconds: int | Omit | None
        if isinstance(self.delete_after_seconds, Omit):
            delete_after_seconds = OMIT
        else:
            delete_after_seconds = self.delete_after_seconds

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

        stop_after_seconds: int | Omit | None
        if isinstance(self.stop_after_seconds, Omit):
            stop_after_seconds = OMIT
        else:
            stop_after_seconds = self.stop_after_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if delete_after_seconds is not OMIT:
            field_dict["delete_after_seconds"] = delete_after_seconds
        if recipe is not OMIT:
            field_dict["recipe"] = recipe
        if reclamation is not OMIT:
            field_dict["reclamation"] = reclamation
        if stop_after_seconds is not OMIT:
            field_dict["stop_after_seconds"] = stop_after_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reclamation import Reclamation
        from ..models.template_config_recipe import TemplateConfigRecipe

        d = dict(src_dict)

        def _parse_delete_after_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        delete_after_seconds = _parse_delete_after_seconds(d.pop("delete_after_seconds", OMIT))

        _recipe = d.pop("recipe", OMIT)
        recipe: TemplateConfigRecipe | Omit
        if isinstance(_recipe, Omit):
            recipe = OMIT
        else:
            recipe = TemplateConfigRecipe.from_dict(_recipe)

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

        def _parse_stop_after_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        stop_after_seconds = _parse_stop_after_seconds(d.pop("stop_after_seconds", OMIT))

        template_config = cls(
            delete_after_seconds=delete_after_seconds,
            recipe=recipe,
            reclamation=reclamation,
            stop_after_seconds=stop_after_seconds,
        )

        return template_config
