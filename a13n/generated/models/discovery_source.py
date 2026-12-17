from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.discovery_source_kind import DiscoverySourceKind
from ..types import OMIT, Omit

T = TypeVar("T", bound="DiscoverySource")


@_attrs_define(repr=False)
class DiscoverySource:
    """
    Attributes:
        description (str):
        display_name (str):
        group_name (None | str):
        id (str):
        kind (DiscoverySourceKind):
        default_tool_prefix (Literal[False] | None | str | Omit):
        fallback_group_name (None | str | Omit):
    """

    description: str
    display_name: str
    group_name: str | None
    id: str
    kind: DiscoverySourceKind
    default_tool_prefix: Literal[False] | str | Omit | None = OMIT
    fallback_group_name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        display_name = self.display_name

        group_name: str | None
        group_name = self.group_name

        id = self.id

        kind = self.kind.value

        default_tool_prefix: Literal[False] | str | Omit | None
        if isinstance(self.default_tool_prefix, Omit):
            default_tool_prefix = OMIT
        else:
            default_tool_prefix = self.default_tool_prefix

        fallback_group_name: str | Omit | None
        if isinstance(self.fallback_group_name, Omit):
            fallback_group_name = OMIT
        else:
            fallback_group_name = self.fallback_group_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "display_name": display_name,
                "group_name": group_name,
                "id": id,
                "kind": kind,
            }
        )
        if default_tool_prefix is not OMIT:
            field_dict["default_tool_prefix"] = default_tool_prefix
        if fallback_group_name is not OMIT:
            field_dict["fallback_group_name"] = fallback_group_name

        from a13n._union import choose_union

        if "default_tool_prefix" in field_dict:
            choose_union(field_dict["default_tool_prefix"], "b87acad4226d")

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        display_name = d.pop("display_name")

        def _parse_group_name(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        group_name = _parse_group_name(d.pop("group_name"))

        id = d.pop("id")

        kind = DiscoverySourceKind(d.pop("kind"))

        def _parse_default_tool_prefix(data: object) -> Literal[False] | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "b87acad4226d")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                default_tool_prefix_type_1 = data
                if default_tool_prefix_type_1 or type(default_tool_prefix_type_1) is not bool:
                    raise ValueError("default_tool_prefix_type_1 does not match its Service const")
                default_tool_prefix_type_1 = cast(Literal[False], default_tool_prefix_type_1)
                return default_tool_prefix_type_1
            raise ValueError("Value does not match its Service union branch")

        default_tool_prefix = _parse_default_tool_prefix(d.pop("default_tool_prefix", OMIT))

        def _parse_fallback_group_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        fallback_group_name = _parse_fallback_group_name(d.pop("fallback_group_name", OMIT))

        discovery_source = cls(
            description=description,
            display_name=display_name,
            group_name=group_name,
            id=id,
            kind=kind,
            default_tool_prefix=default_tool_prefix,
            fallback_group_name=fallback_group_name,
        )

        return discovery_source
