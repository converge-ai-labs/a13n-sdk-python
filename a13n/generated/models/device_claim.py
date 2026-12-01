from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="DeviceClaim")


@_attrs_define(repr=False)
class DeviceClaim:
    """
    Attributes:
        default_working_directory (str):
        device_id (str):
        name (str):
        computer_use (bool | Omit):
        environment_id (None | str | Omit):
        full_control (bool | Omit):
    """

    default_working_directory: str
    device_id: str
    name: str
    computer_use: bool | Omit = OMIT
    environment_id: str | Omit | None = OMIT
    full_control: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        default_working_directory = self.default_working_directory

        device_id = self.device_id

        name = self.name

        computer_use = self.computer_use

        environment_id: str | Omit | None
        if isinstance(self.environment_id, Omit):
            environment_id = OMIT
        else:
            environment_id = self.environment_id

        full_control = self.full_control

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "default_working_directory": default_working_directory,
                "device_id": device_id,
                "name": name,
            }
        )
        if computer_use is not OMIT:
            field_dict["computer_use"] = computer_use
        if environment_id is not OMIT:
            field_dict["environment_id"] = environment_id
        if full_control is not OMIT:
            field_dict["full_control"] = full_control

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_working_directory = d.pop("default_working_directory")

        device_id = d.pop("device_id")

        name = d.pop("name")

        computer_use = d.pop("computer_use", OMIT)

        def _parse_environment_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        environment_id = _parse_environment_id(d.pop("environment_id", OMIT))

        full_control = d.pop("full_control", OMIT)

        device_claim = cls(
            default_working_directory=default_working_directory,
            device_id=device_id,
            name=name,
            computer_use=computer_use,
            environment_id=environment_id,
            full_control=full_control,
        )

        return device_claim
