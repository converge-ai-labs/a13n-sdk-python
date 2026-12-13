from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.git_hub_source import GitHubSource
    from ..models.upload_source import UploadSource


T = TypeVar("T", bound="SkillRevisionCreate")


@_attrs_define(repr=False)
class SkillRevisionCreate:
    """
    Attributes:
        source (GitHubSource | UploadSource):
        make_default (bool | Omit):
        note (None | str | Omit):
    """

    source: GitHubSource | UploadSource
    make_default: bool | Omit = OMIT
    note: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.upload_source import UploadSource

        source: dict[str, Any]
        if isinstance(self.source, UploadSource):
            source = self.source.to_dict()
        else:
            source = self.source.to_dict()

        make_default = self.make_default

        note: str | Omit | None
        if isinstance(self.note, Omit):
            note = OMIT
        else:
            note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
            }
        )
        if make_default is not OMIT:
            field_dict["make_default"] = make_default
        if note is not OMIT:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_source import GitHubSource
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

        make_default = d.pop("make_default", OMIT)

        def _parse_note(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        note = _parse_note(d.pop("note", OMIT))

        skill_revision_create = cls(
            source=source,
            make_default=make_default,
            note=note,
        )

        return skill_revision_create
