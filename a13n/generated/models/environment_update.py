from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.idle_policy import IdlePolicy
    from ..models.reclamation import Reclamation


T = TypeVar("T", bound="EnvironmentUpdate")


@_attrs_define(repr=False)
class EnvironmentUpdate:
    """Omitted fields stay unchanged. Null idle_policy restores template inheritance. A new external endpoint
    requires its token.

        Attributes:
            endpoint (None | str | Unset):
            idle_policy (IdlePolicy | None | Unset):
            name (None | str | Unset):
            reclamation (None | Reclamation | Unset):
            token (None | str | Unset):
    """

    endpoint: str | Unset | None = UNSET
    idle_policy: IdlePolicy | Unset | None = UNSET
    name: str | Unset | None = UNSET
    reclamation: Reclamation | Unset | None = UNSET
    token: str | Unset | None = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        endpoint: str | Unset | None
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        idle_policy: dict[str, Any] | Unset | None
        if isinstance(self.idle_policy, Unset):
            idle_policy = UNSET
        elif isinstance(self.idle_policy, IdlePolicy):
            idle_policy = self.idle_policy.to_dict()
        else:
            idle_policy = self.idle_policy

        name: str | Unset | None
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        reclamation: dict[str, Any] | Unset | None
        if isinstance(self.reclamation, Unset):
            reclamation = UNSET
        elif isinstance(self.reclamation, Reclamation):
            reclamation = self.reclamation.to_dict()
        else:
            reclamation = self.reclamation

        token: str | Unset | None
        if isinstance(self.token, Unset):
            token = UNSET
        else:
            token = self.token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if idle_policy is not UNSET:
            field_dict["idle_policy"] = idle_policy
        if name is not UNSET:
            field_dict["name"] = name
        if reclamation is not UNSET:
            field_dict["reclamation"] = reclamation
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.idle_policy import IdlePolicy
        from ..models.reclamation import Reclamation

        d = dict(src_dict)

        def _parse_endpoint(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))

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

        def _parse_name(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        name = _parse_name(d.pop("name", UNSET))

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

        def _parse_token(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        token = _parse_token(d.pop("token", UNSET))

        environment_update = cls(
            endpoint=endpoint,
            idle_policy=idle_policy,
            name=name,
            reclamation=reclamation,
            token=token,
        )

        return environment_update
