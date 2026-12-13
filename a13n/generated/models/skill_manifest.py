from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_path_trigger import FilePathTrigger
    from ..models.git_hub_source import GitHubSource
    from ..models.shell_command_trigger import ShellCommandTrigger
    from ..models.skill_file import SkillFile
    from ..models.tool_group_trigger import ToolGroupTrigger
    from ..models.tool_trigger import ToolTrigger
    from ..models.upload_source import UploadSource


T = TypeVar("T", bound="SkillManifest")


@_attrs_define(repr=False)
class SkillManifest:
    """The frozen configuration of a skill revision: what its SKILL.md declares and the exact package bytes.

    Attributes:
        description (str):
        files (list[SkillFile]):
        name (str):
        package_digest (str):
        package_size (int):
        root (str): The archive directory holding SKILL.md: "" or "<directory>/"
        size (int): Expanded bytes of all files
        source (GitHubSource | UploadSource):
        expose_in_instructions (bool | None | Omit):
        triggers (list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit):
    """

    description: str
    files: list[SkillFile]
    name: str
    package_digest: str
    package_size: int
    root: str
    size: int
    source: GitHubSource | UploadSource
    expose_in_instructions: bool | Omit | None = OMIT
    triggers: list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.file_path_trigger import FilePathTrigger
        from ..models.shell_command_trigger import ShellCommandTrigger
        from ..models.tool_trigger import ToolTrigger
        from ..models.upload_source import UploadSource

        description = self.description

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        name = self.name

        package_digest = self.package_digest

        package_size = self.package_size

        root = self.root

        size = self.size

        source: dict[str, Any]
        if isinstance(self.source, UploadSource):
            source = self.source.to_dict()
        else:
            source = self.source.to_dict()

        expose_in_instructions: bool | Omit | None
        if isinstance(self.expose_in_instructions, Omit):
            expose_in_instructions = OMIT
        else:
            expose_in_instructions = self.expose_in_instructions

        triggers: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.triggers, Omit):
            triggers = []
            for triggers_item_data in self.triggers:
                triggers_item: dict[str, Any]
                if isinstance(triggers_item_data, ShellCommandTrigger):
                    triggers_item = triggers_item_data.to_dict()
                elif isinstance(triggers_item_data, FilePathTrigger):
                    triggers_item = triggers_item_data.to_dict()
                elif isinstance(triggers_item_data, ToolTrigger):
                    triggers_item = triggers_item_data.to_dict()
                else:
                    triggers_item = triggers_item_data.to_dict()

                triggers.append(triggers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "files": files,
                "name": name,
                "package_digest": package_digest,
                "package_size": package_size,
                "root": root,
                "size": size,
                "source": source,
            }
        )
        if expose_in_instructions is not OMIT:
            field_dict["expose_in_instructions"] = expose_in_instructions
        if triggers is not OMIT:
            field_dict["triggers"] = triggers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_path_trigger import FilePathTrigger
        from ..models.git_hub_source import GitHubSource
        from ..models.shell_command_trigger import ShellCommandTrigger
        from ..models.skill_file import SkillFile
        from ..models.tool_group_trigger import ToolGroupTrigger
        from ..models.tool_trigger import ToolTrigger
        from ..models.upload_source import UploadSource

        d = dict(src_dict)
        description = d.pop("description")

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = SkillFile.from_dict(files_item_data)

            files.append(files_item)

        name = d.pop("name")

        package_digest = d.pop("package_digest")

        package_size = d.pop("package_size")

        root = d.pop("root")

        size = d.pop("size")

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

        def _parse_expose_in_instructions(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        expose_in_instructions = _parse_expose_in_instructions(d.pop("expose_in_instructions", OMIT))

        _triggers = d.pop("triggers", OMIT)
        triggers: list[FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger] | Omit = OMIT
        if _triggers is not OMIT:
            triggers = []
            for triggers_item_data in _triggers:

                def _parse_triggers_item(
                    data: object,
                ) -> FilePathTrigger | ShellCommandTrigger | ToolGroupTrigger | ToolTrigger:
                    from a13n._union import choose_union

                    branch = choose_union(data, "3b123e1fac74")
                    if branch == 0:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_0 = ShellCommandTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_0
                    if branch == 1:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_1 = FilePathTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_1
                    if branch == 2:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_2 = ToolTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_2
                    if branch == 3:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_skill_trigger_type_3 = ToolGroupTrigger.from_dict(data)

                        return componentsschemas_skill_trigger_type_3
                    raise ValueError("Value does not match its Service union branch")

                triggers_item = _parse_triggers_item(triggers_item_data)

                triggers.append(triggers_item)

        skill_manifest = cls(
            description=description,
            files=files,
            name=name,
            package_digest=package_digest,
            package_size=package_size,
            root=root,
            size=size,
            source=source,
            expose_in_instructions=expose_in_instructions,
            triggers=triggers,
        )

        return skill_manifest
