from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.idle_policy import IdlePolicy
    from ..models.reclamation import Reclamation


T = TypeVar("T", bound="EnvironmentUpdate")


@_attrs_define(repr=False)
class EnvironmentUpdate:
    """Omitted fields stay unchanged. Null idle_policy restores template inheritance. A new external endpoint
    requires its token.

        Attributes:
            endpoint (None | str | Omit):
            idle_policy (IdlePolicy | None | Omit):
            name (None | str | Omit):
            reclamation (None | Reclamation | Omit):
            token (None | str | Omit):
    """

    endpoint: str | Omit | None = OMIT
    idle_policy: IdlePolicy | Omit | None = OMIT
    name: str | Omit | None = OMIT
    reclamation: Reclamation | Omit | None = OMIT
    token: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        endpoint: str | Omit | None
        if isinstance(self.endpoint, Omit):
            endpoint = OMIT
        else:
            endpoint = self.endpoint

        idle_policy: dict[str, Any] | Omit | None
        if isinstance(self.idle_policy, Omit):
            idle_policy = OMIT
        elif isinstance(self.idle_policy, IdlePolicy):
            idle_policy = self.idle_policy.to_dict()
        else:
            idle_policy = self.idle_policy

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        reclamation: dict[str, Any] | Omit | None
        if isinstance(self.reclamation, Omit):
            reclamation = OMIT
        elif isinstance(self.reclamation, Reclamation):
            reclamation = self.reclamation.to_dict()
        else:
            reclamation = self.reclamation

        token: str | Omit | None
        if isinstance(self.token, Omit):
            token = OMIT
        else:
            token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if endpoint is not OMIT:
            field_dict["endpoint"] = endpoint
        if idle_policy is not OMIT:
            field_dict["idle_policy"] = idle_policy
        if name is not OMIT:
            field_dict["name"] = name
        if reclamation is not OMIT:
            field_dict["reclamation"] = reclamation
        if token is not OMIT:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        d = dict(src_dict)

        def _parse_endpoint(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        endpoint = _parse_endpoint(d.pop("endpoint", OMIT))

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

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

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

        def _parse_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        token = _parse_token(d.pop("token", OMIT))

        environment_update = cls(
            endpoint=endpoint,
            idle_policy=idle_policy,
            name=name,
            reclamation=reclamation,
            token=token,
        )

        return environment_update
