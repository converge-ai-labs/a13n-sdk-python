from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="GitHubSource")


@_attrs_define(repr=False)
class GitHubSource:
    """A directory of a public GitHub repository.

    `ref` defaults to the default branch. On a request `commit` is an optional expectation the resolved ref
    must meet; in a manifest it records the commit the package was read from.

        Attributes:
            kind (Literal['github']):
            repository (str):
            commit (None | str | Omit):
            path (str | Omit):
            ref (None | str | Omit):
    """

    kind: Literal["github"]
    repository: str
    commit: str | Omit | None = OMIT
    path: str | Omit = OMIT
    ref: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        repository = self.repository

        commit: str | Omit | None
        if isinstance(self.commit, Omit):
            commit = OMIT
        else:
            commit = self.commit

        path = self.path

        ref: str | Omit | None
        if isinstance(self.ref, Omit):
            ref = OMIT
        else:
            ref = self.ref

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "repository": repository,
            }
        )
        if commit is not OMIT:
            field_dict["commit"] = commit
        if path is not OMIT:
            field_dict["path"] = path
        if ref is not OMIT:
            field_dict["ref"] = ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")
        if kind != "github" or type(kind) is not str:
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["github"], kind)

        repository = d.pop("repository")

        def _parse_commit(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        commit = _parse_commit(d.pop("commit", OMIT))

        path = d.pop("path", OMIT)

        def _parse_ref(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        ref = _parse_ref(d.pop("ref", OMIT))

        git_hub_source = cls(
            kind=kind,
            repository=repository,
            commit=commit,
            path=path,
            ref=ref,
        )

        return git_hub_source
