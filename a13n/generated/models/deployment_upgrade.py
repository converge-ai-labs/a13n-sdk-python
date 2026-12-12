from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.deployment_upgrade_target import DeploymentUpgradeTarget
from ..types import OMIT, Omit

T = TypeVar("T", bound="DeploymentUpgrade")


@_attrs_define(repr=False)
class DeploymentUpgrade:
    """
    Attributes:
        target (DeploymentUpgradeTarget):
        api_token (None | str | Omit):
        target_fingerprint (str | Omit): The upgrade target fingerprint from the deployment view.
    """

    target: DeploymentUpgradeTarget
    api_token: str | Omit | None = OMIT
    target_fingerprint: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        target = self.target.value

        api_token: str | Omit | None
        if isinstance(self.api_token, Omit):
            api_token = OMIT
        else:
            api_token = self.api_token

        target_fingerprint = self.target_fingerprint

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "target": target,
            }
        )
        if api_token is not OMIT:
            field_dict["api_token"] = api_token
        if target_fingerprint is not OMIT:
            field_dict["target_fingerprint"] = target_fingerprint

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target = DeploymentUpgradeTarget(d.pop("target"))

        def _parse_api_token(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        api_token = _parse_api_token(d.pop("api_token", OMIT))

        target_fingerprint = d.pop("target_fingerprint", OMIT)

        deployment_upgrade = cls(
            target=target,
            api_token=api_token,
            target_fingerprint=target_fingerprint,
        )

        return deployment_upgrade
