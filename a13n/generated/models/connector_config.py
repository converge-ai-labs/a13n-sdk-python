from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.connector_config_setup import ConnectorConfigSetup


T = TypeVar("T", bound="ConnectorConfig")


@_attrs_define(repr=False)
class ConnectorConfig:
    """One app of a connector provider and the actions it exposes; `setup` is validated by the provider type.

    Attributes:
        actions (list[str]):
        app (str):
        setup (ConnectorConfigSetup | Omit):
        tool_prefix (bool | str | Omit):
    """

    actions: list[str]
    app: str
    setup: ConnectorConfigSetup | Omit = OMIT
    tool_prefix: bool | str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        actions = self.actions

        app = self.app

        setup: dict[str, Any] | Omit = OMIT
        if not isinstance(self.setup, Omit):
            setup = self.setup.to_dict()

        tool_prefix: bool | str | Omit
        if isinstance(self.tool_prefix, Omit):
            tool_prefix = OMIT
        else:
            tool_prefix = self.tool_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actions": actions,
                "app": app,
            }
        )
        if setup is not OMIT:
            field_dict["setup"] = setup
        if tool_prefix is not OMIT:
            field_dict["tool_prefix"] = tool_prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connector_config_setup import ConnectorConfigSetup

        d = dict(src_dict)
        actions = cast(list[str], d.pop("actions"))

        app = d.pop("app")

        _setup = d.pop("setup", OMIT)
        setup: ConnectorConfigSetup | Omit
        if isinstance(_setup, Omit):
            setup = OMIT
        else:
            setup = ConnectorConfigSetup.from_dict(_setup)

        def _parse_tool_prefix(data: object) -> bool | str | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "9dce35637b01")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                return cast(bool, data)
            raise ValueError("Value does not match its Service union branch")

        tool_prefix = _parse_tool_prefix(d.pop("tool_prefix", OMIT))

        connector_config = cls(
            actions=actions,
            app=app,
            setup=setup,
            tool_prefix=tool_prefix,
        )

        return connector_config
