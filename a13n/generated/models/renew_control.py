from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="RenewControl")


@_attrs_define(repr=False)
class RenewControl:
    """
    Attributes:
        episode (int):
        generation (int):
        lease_seconds (int | None | Omit):
    """

    episode: int
    generation: int
    lease_seconds: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        episode = self.episode

        generation = self.generation

        lease_seconds: int | Omit | None
        if isinstance(self.lease_seconds, Omit):
            lease_seconds = OMIT
        else:
            lease_seconds = self.lease_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "episode": episode,
                "generation": generation,
            }
        )
        if lease_seconds is not OMIT:
            field_dict["lease_seconds"] = lease_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        episode = d.pop("episode")

        generation = d.pop("generation")

        def _parse_lease_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        lease_seconds = _parse_lease_seconds(d.pop("lease_seconds", OMIT))

        renew_control = cls(
            episode=episode,
            generation=generation,
            lease_seconds=lease_seconds,
        )

        return renew_control
