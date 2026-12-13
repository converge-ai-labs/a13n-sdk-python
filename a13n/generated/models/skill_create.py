from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.git_hub_source import GitHubSource
    from ..models.skill_create_labels import SkillCreateLabels
    from ..models.upload_source import UploadSource


T = TypeVar("T", bound="SkillCreate")


@_attrs_define(repr=False)
class SkillCreate:
    """`name` and `description` default to what the package's SKILL.md declares.

    Attributes:
        source (GitHubSource | UploadSource):
        description (None | str | Omit):
        labels (SkillCreateLabels | Omit):
        name (None | str | Omit):
    """

    source: GitHubSource | UploadSource
    description: str | Omit | None = OMIT
    labels: SkillCreateLabels | Omit = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.upload_source import UploadSource

        source: dict[str, Any]
        if isinstance(self.source, UploadSource):
            source = self.source.to_dict()
        else:
            source = self.source.to_dict()

        description: str | Omit | None
        if isinstance(self.description, Omit):
            description = OMIT
        else:
            description = self.description

        labels: dict[str, Any] | Omit = OMIT
        if not isinstance(self.labels, Omit):
            labels = self.labels.to_dict()

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
            }
        )
        if description is not OMIT:
            field_dict["description"] = description
        if labels is not OMIT:
            field_dict["labels"] = labels
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_source import GitHubSource
        from ..models.skill_create_labels import SkillCreateLabels
        from ..models.upload_source import UploadSource

        d = dict(src_dict)

        def _parse_source(data: object) -> GitHubSource | UploadSource:
            from a13n._union import choose_union

            branch = choose_union(data, "a44407a510ae")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                source_type_0 = UploadSource.from_dict(data)

                return source_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                source_type_1 = GitHubSource.from_dict(data)

                return source_type_1
            raise ValueError("Value does not match its Service union branch")

        source = _parse_source(d.pop("source"))

        def _parse_description(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        description = _parse_description(d.pop("description", OMIT))

        _labels = d.pop("labels", OMIT)
        labels: SkillCreateLabels | Omit
        if isinstance(_labels, Omit):
            labels = OMIT
        else:
            labels = SkillCreateLabels.from_dict(_labels)

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        skill_create = cls(
            source=source,
            description=description,
            labels=labels,
            name=name,
        )

        return skill_create
