from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.agent_override_output_lazy_environment_type_0 import AgentOverrideOutputLazyEnvironmentType0
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.agent_model_characteristics import AgentModelCharacteristics
    from ..models.agent_override_output_model_settings_type_0 import AgentOverrideOutputModelSettingsType0
    from ..models.agent_override_output_toolsets_type_0 import AgentOverrideOutputToolsetsType0
    from ..models.agent_reviewer import AgentReviewer
    from ..models.client_tool_definition import ClientToolDefinition
    from ..models.connection_selection import ConnectionSelection
    from ..models.isolated_skill_sync import IsolatedSkillSync
    from ..models.media_understanding_selection import MediaUnderstandingSelection
    from ..models.native_tool_search import NativeToolSearch
    from ..models.output_spec import OutputSpec
    from ..models.plugin_selection import PluginSelection
    from ..models.retry_override import RetryOverride
    from ..models.shared_skill_sync import SharedSkillSync
    from ..models.skill_policy import SkillPolicy
    from ..models.skill_selection import SkillSelection
    from ..models.subagents_output import SubagentsOutput
    from ..models.tool_search import ToolSearch


T = TypeVar("T", bound="AgentOverrideOutput")


@_attrs_define(repr=False)
class AgentOverrideOutput:
    """What one run changes of its revision's configuration; an omitted or null field keeps the revision's.

    `toolsets` replaces whole toolsets; `retries` replaces supplied members.
    Every other field, including `subagents`, replaces the whole value.

        Attributes:
            builtin_skills (list[Literal['platform-operations']] | None | Omit):
            client_tools (list[ClientToolDefinition] | None | Omit):
            connection_tools (list[ConnectionSelection] | None | Omit):
            instructions (None | str | Omit):
            lazy_environment (AgentOverrideOutputLazyEnvironmentType0 | bool | None | Omit):
            media_understanding (MediaUnderstandingSelection | None | Omit):
            model (None | str | Omit):
            model_characteristics (AgentModelCharacteristics | None | Omit):
            model_settings (AgentOverrideOutputModelSettingsType0 | None | Omit):
            output_spec (None | OutputSpec | Omit):
            plugins (list[PluginSelection] | None | Omit):
            retries (None | RetryOverride | Omit):
            reviewer (AgentReviewer | None | Omit):
            skill_policy (None | SkillPolicy | Omit):
            skill_sync (IsolatedSkillSync | None | SharedSkillSync | Omit):
            skills (list[SkillSelection] | None | Omit):
            subagents (None | SubagentsOutput | Omit):
            tool_search (NativeToolSearch | None | ToolSearch | Omit):
            toolsets (AgentOverrideOutputToolsetsType0 | None | Omit):
    """

    builtin_skills: list[Literal["platform-operations"]] | Omit | None = OMIT
    client_tools: list[ClientToolDefinition] | Omit | None = OMIT
    connection_tools: list[ConnectionSelection] | Omit | None = OMIT
    instructions: str | Omit | None = OMIT
    lazy_environment: AgentOverrideOutputLazyEnvironmentType0 | bool | Omit | None = OMIT
    media_understanding: MediaUnderstandingSelection | Omit | None = OMIT
    model: str | Omit | None = OMIT
    model_characteristics: AgentModelCharacteristics | Omit | None = OMIT
    model_settings: AgentOverrideOutputModelSettingsType0 | Omit | None = OMIT
    output_spec: OutputSpec | Omit | None = OMIT
    plugins: list[PluginSelection] | Omit | None = OMIT
    retries: RetryOverride | Omit | None = OMIT
    reviewer: AgentReviewer | Omit | None = OMIT
    skill_policy: SkillPolicy | Omit | None = OMIT
    skill_sync: IsolatedSkillSync | SharedSkillSync | Omit | None = OMIT
    skills: list[SkillSelection] | Omit | None = OMIT
    subagents: SubagentsOutput | Omit | None = OMIT
    tool_search: NativeToolSearch | ToolSearch | Omit | None = OMIT
    toolsets: AgentOverrideOutputToolsetsType0 | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_model_characteristics import AgentModelCharacteristics
        from ..models.agent_override_output_model_settings_type_0 import (
            AgentOverrideOutputModelSettingsType0,
        )
        from ..models.agent_override_output_toolsets_type_0 import AgentOverrideOutputToolsetsType0
        from ..models.agent_reviewer import AgentReviewer
        from ..models.isolated_skill_sync import IsolatedSkillSync
        from ..models.media_understanding_selection import MediaUnderstandingSelection
        from ..models.native_tool_search import NativeToolSearch
        from ..models.output_spec import OutputSpec
        from ..models.retry_override import RetryOverride
        from ..models.shared_skill_sync import SharedSkillSync
        from ..models.skill_policy import SkillPolicy
        from ..models.subagents_output import SubagentsOutput
        from ..models.tool_search import ToolSearch

        builtin_skills: list[Literal["platform-operations"]] | Omit | None
        if isinstance(self.builtin_skills, Omit):
            builtin_skills = OMIT
        elif isinstance(self.builtin_skills, list):
            builtin_skills = self.builtin_skills

        else:
            builtin_skills = self.builtin_skills

        client_tools: list[dict[str, Any]] | Omit | None
        if isinstance(self.client_tools, Omit):
            client_tools = OMIT
        elif isinstance(self.client_tools, list):
            client_tools = []
            for client_tools_type_0_item_data in self.client_tools:
                client_tools_type_0_item = client_tools_type_0_item_data.to_dict()
                client_tools.append(client_tools_type_0_item)

        else:
            client_tools = self.client_tools

        connection_tools: list[dict[str, Any]] | Omit | None
        if isinstance(self.connection_tools, Omit):
            connection_tools = OMIT
        elif isinstance(self.connection_tools, list):
            connection_tools = []
            for connection_tools_type_0_item_data in self.connection_tools:
                connection_tools_type_0_item = connection_tools_type_0_item_data.to_dict()
                connection_tools.append(connection_tools_type_0_item)

        else:
            connection_tools = self.connection_tools

        instructions: str | Omit | None
        if isinstance(self.instructions, Omit):
            instructions = OMIT
        else:
            instructions = self.instructions

        lazy_environment: bool | str | Omit | None
        if isinstance(self.lazy_environment, Omit):
            lazy_environment = OMIT
        elif isinstance(self.lazy_environment, AgentOverrideOutputLazyEnvironmentType0):
            lazy_environment = self.lazy_environment.value
        else:
            lazy_environment = self.lazy_environment

        media_understanding: dict[str, Any] | Omit | None
        if isinstance(self.media_understanding, Omit):
            media_understanding = OMIT
        elif isinstance(self.media_understanding, MediaUnderstandingSelection):
            media_understanding = self.media_understanding.to_dict()
        else:
            media_understanding = self.media_understanding

        model: str | Omit | None
        if isinstance(self.model, Omit):
            model = OMIT
        else:
            model = self.model

        model_characteristics: dict[str, Any] | Omit | None
        if isinstance(self.model_characteristics, Omit):
            model_characteristics = OMIT
        elif isinstance(self.model_characteristics, AgentModelCharacteristics):
            model_characteristics = self.model_characteristics.to_dict()
        else:
            model_characteristics = self.model_characteristics

        model_settings: dict[str, Any] | Omit | None
        if isinstance(self.model_settings, Omit):
            model_settings = OMIT
        elif isinstance(self.model_settings, AgentOverrideOutputModelSettingsType0):
            model_settings = self.model_settings.to_dict()
        else:
            model_settings = self.model_settings

        output_spec: dict[str, Any] | Omit | None
        if isinstance(self.output_spec, Omit):
            output_spec = OMIT
        elif isinstance(self.output_spec, OutputSpec):
            output_spec = self.output_spec.to_dict()
        else:
            output_spec = self.output_spec

        plugins: list[dict[str, Any]] | Omit | None
        if isinstance(self.plugins, Omit):
            plugins = OMIT
        elif isinstance(self.plugins, list):
            plugins = []
            for plugins_type_0_item_data in self.plugins:
                plugins_type_0_item = plugins_type_0_item_data.to_dict()
                plugins.append(plugins_type_0_item)

        else:
            plugins = self.plugins

        retries: dict[str, Any] | Omit | None
        if isinstance(self.retries, Omit):
            retries = OMIT
        elif isinstance(self.retries, RetryOverride):
            retries = self.retries.to_dict()
        else:
            retries = self.retries

        reviewer: dict[str, Any] | Omit | None
        if isinstance(self.reviewer, Omit):
            reviewer = OMIT
        elif isinstance(self.reviewer, AgentReviewer):
            reviewer = self.reviewer.to_dict()
        else:
            reviewer = self.reviewer

        skill_policy: dict[str, Any] | Omit | None
        if isinstance(self.skill_policy, Omit):
            skill_policy = OMIT
        elif isinstance(self.skill_policy, SkillPolicy):
            skill_policy = self.skill_policy.to_dict()
        else:
            skill_policy = self.skill_policy

        skill_sync: dict[str, Any] | Omit | None
        if isinstance(self.skill_sync, Omit):
            skill_sync = OMIT
        elif isinstance(self.skill_sync, SharedSkillSync):
            skill_sync = self.skill_sync.to_dict()
        elif isinstance(self.skill_sync, IsolatedSkillSync):
            skill_sync = self.skill_sync.to_dict()
        else:
            skill_sync = self.skill_sync

        skills: list[dict[str, Any]] | Omit | None
        if isinstance(self.skills, Omit):
            skills = OMIT
        elif isinstance(self.skills, list):
            skills = []
            for skills_type_0_item_data in self.skills:
                skills_type_0_item = skills_type_0_item_data.to_dict()
                skills.append(skills_type_0_item)

        else:
            skills = self.skills

        subagents: dict[str, Any] | Omit | None
        if isinstance(self.subagents, Omit):
            subagents = OMIT
        elif isinstance(self.subagents, SubagentsOutput):
            subagents = self.subagents.to_dict()
        else:
            subagents = self.subagents

        tool_search: dict[str, Any] | Omit | None
        if isinstance(self.tool_search, Omit):
            tool_search = OMIT
        elif isinstance(self.tool_search, ToolSearch):
            tool_search = self.tool_search.to_dict()
        elif isinstance(self.tool_search, NativeToolSearch):
            tool_search = self.tool_search.to_dict()
        else:
            tool_search = self.tool_search

        toolsets: dict[str, Any] | Omit | None
        if isinstance(self.toolsets, Omit):
            toolsets = OMIT
        elif isinstance(self.toolsets, AgentOverrideOutputToolsetsType0):
            toolsets = self.toolsets.to_dict()
        else:
            toolsets = self.toolsets

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if builtin_skills is not OMIT:
            field_dict["builtin_skills"] = builtin_skills
        if client_tools is not OMIT:
            field_dict["client_tools"] = client_tools
        if connection_tools is not OMIT:
            field_dict["connection_tools"] = connection_tools
        if instructions is not OMIT:
            field_dict["instructions"] = instructions
        if lazy_environment is not OMIT:
            field_dict["lazy_environment"] = lazy_environment
        if media_understanding is not OMIT:
            field_dict["media_understanding"] = media_understanding
        if model is not OMIT:
            field_dict["model"] = model
        if model_characteristics is not OMIT:
            field_dict["model_characteristics"] = model_characteristics
        if model_settings is not OMIT:
            field_dict["model_settings"] = model_settings
        if output_spec is not OMIT:
            field_dict["output_spec"] = output_spec
        if plugins is not OMIT:
            field_dict["plugins"] = plugins
        if retries is not OMIT:
            field_dict["retries"] = retries
        if reviewer is not OMIT:
            field_dict["reviewer"] = reviewer
        if skill_policy is not OMIT:
            field_dict["skill_policy"] = skill_policy
        if skill_sync is not OMIT:
            field_dict["skill_sync"] = skill_sync
        if skills is not OMIT:
            field_dict["skills"] = skills
        if subagents is not OMIT:
            field_dict["subagents"] = subagents
        if tool_search is not OMIT:
            field_dict["tool_search"] = tool_search
        if toolsets is not OMIT:
            field_dict["toolsets"] = toolsets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_model_characteristics import AgentModelCharacteristics
        from ..models.agent_override_output_model_settings_type_0 import (
            AgentOverrideOutputModelSettingsType0,
        )
        from ..models.agent_override_output_toolsets_type_0 import AgentOverrideOutputToolsetsType0
        from ..models.agent_reviewer import AgentReviewer
        from ..models.client_tool_definition import ClientToolDefinition
        from ..models.connection_selection import ConnectionSelection
        from ..models.isolated_skill_sync import IsolatedSkillSync
        from ..models.media_understanding_selection import MediaUnderstandingSelection
        from ..models.native_tool_search import NativeToolSearch
        from ..models.output_spec import OutputSpec
        from ..models.plugin_selection import PluginSelection
        from ..models.retry_override import RetryOverride
        from ..models.shared_skill_sync import SharedSkillSync
        from ..models.skill_policy import SkillPolicy
        from ..models.skill_selection import SkillSelection
        from ..models.subagents_output import SubagentsOutput
        from ..models.tool_search import ToolSearch

        d = dict(src_dict)

        def _parse_builtin_skills(data: object) -> list[Literal["platform-operations"]] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                builtin_skills_type_0 = []
                _builtin_skills_type_0 = data
                for builtin_skills_type_0_item_data in _builtin_skills_type_0:
                    builtin_skills_type_0_item = cast(Literal["platform-operations"], builtin_skills_type_0_item_data)
                    if builtin_skills_type_0_item != "platform-operations":
                        raise ValueError(
                            f"builtin_skills_type_0_item must match const 'platform-operations', got '{builtin_skills_type_0_item}'"
                        )
                    builtin_skills_type_0.append(builtin_skills_type_0_item)

                return builtin_skills_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Literal["platform-operations"]] | Omit | None, data)

        builtin_skills = _parse_builtin_skills(d.pop("builtin_skills", OMIT))

        def _parse_client_tools(data: object) -> list[ClientToolDefinition] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                client_tools_type_0 = []
                _client_tools_type_0 = data
                for client_tools_type_0_item_data in _client_tools_type_0:
                    client_tools_type_0_item = ClientToolDefinition.from_dict(client_tools_type_0_item_data)

                    client_tools_type_0.append(client_tools_type_0_item)

                return client_tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClientToolDefinition] | Omit | None, data)

        client_tools = _parse_client_tools(d.pop("client_tools", OMIT))

        def _parse_connection_tools(data: object) -> list[ConnectionSelection] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                connection_tools_type_0 = []
                _connection_tools_type_0 = data
                for connection_tools_type_0_item_data in _connection_tools_type_0:
                    connection_tools_type_0_item = ConnectionSelection.from_dict(connection_tools_type_0_item_data)

                    connection_tools_type_0.append(connection_tools_type_0_item)

                return connection_tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConnectionSelection] | Omit | None, data)

        connection_tools = _parse_connection_tools(d.pop("connection_tools", OMIT))

        def _parse_instructions(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        instructions = _parse_instructions(d.pop("instructions", OMIT))

        def _parse_lazy_environment(data: object) -> AgentOverrideOutputLazyEnvironmentType0 | bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lazy_environment_type_0 = AgentOverrideOutputLazyEnvironmentType0(data)

                return lazy_environment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentOverrideOutputLazyEnvironmentType0 | bool | Omit | None, data)

        lazy_environment = _parse_lazy_environment(d.pop("lazy_environment", OMIT))

        def _parse_media_understanding(data: object) -> MediaUnderstandingSelection | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                media_understanding_type_0 = MediaUnderstandingSelection.from_dict(data)

                return media_understanding_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MediaUnderstandingSelection | Omit | None, data)

        media_understanding = _parse_media_understanding(d.pop("media_understanding", OMIT))

        def _parse_model(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        model = _parse_model(d.pop("model", OMIT))

        def _parse_model_characteristics(data: object) -> AgentModelCharacteristics | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_characteristics_type_0 = AgentModelCharacteristics.from_dict(data)

                return model_characteristics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentModelCharacteristics | Omit | None, data)

        model_characteristics = _parse_model_characteristics(d.pop("model_characteristics", OMIT))

        def _parse_model_settings(data: object) -> AgentOverrideOutputModelSettingsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_settings_type_0 = AgentOverrideOutputModelSettingsType0.from_dict(data)

                return model_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentOverrideOutputModelSettingsType0 | Omit | None, data)

        model_settings = _parse_model_settings(d.pop("model_settings", OMIT))

        def _parse_output_spec(data: object) -> OutputSpec | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_spec_type_0 = OutputSpec.from_dict(data)

                return output_spec_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(OutputSpec | Omit | None, data)

        output_spec = _parse_output_spec(d.pop("output_spec", OMIT))

        def _parse_plugins(data: object) -> list[PluginSelection] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                plugins_type_0 = []
                _plugins_type_0 = data
                for plugins_type_0_item_data in _plugins_type_0:
                    plugins_type_0_item = PluginSelection.from_dict(plugins_type_0_item_data)

                    plugins_type_0.append(plugins_type_0_item)

                return plugins_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PluginSelection] | Omit | None, data)

        plugins = _parse_plugins(d.pop("plugins", OMIT))

        def _parse_retries(data: object) -> RetryOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retries_type_0 = RetryOverride.from_dict(data)

                return retries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RetryOverride | Omit | None, data)

        retries = _parse_retries(d.pop("retries", OMIT))

        def _parse_reviewer(data: object) -> AgentReviewer | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reviewer_type_0 = AgentReviewer.from_dict(data)

                return reviewer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentReviewer | Omit | None, data)

        reviewer = _parse_reviewer(d.pop("reviewer", OMIT))

        def _parse_skill_policy(data: object) -> SkillPolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                skill_policy_type_0 = SkillPolicy.from_dict(data)

                return skill_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SkillPolicy | Omit | None, data)

        skill_policy = _parse_skill_policy(d.pop("skill_policy", OMIT))

        def _parse_skill_sync(data: object) -> IsolatedSkillSync | SharedSkillSync | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                skill_sync_type_0_type_0 = SharedSkillSync.from_dict(data)

                return skill_sync_type_0_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                skill_sync_type_0_type_1 = IsolatedSkillSync.from_dict(data)

                return skill_sync_type_0_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IsolatedSkillSync | SharedSkillSync | Omit | None, data)

        skill_sync = _parse_skill_sync(d.pop("skill_sync", OMIT))

        def _parse_skills(data: object) -> list[SkillSelection] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skills_type_0 = []
                _skills_type_0 = data
                for skills_type_0_item_data in _skills_type_0:
                    skills_type_0_item = SkillSelection.from_dict(skills_type_0_item_data)

                    skills_type_0.append(skills_type_0_item)

                return skills_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SkillSelection] | Omit | None, data)

        skills = _parse_skills(d.pop("skills", OMIT))

        def _parse_subagents(data: object) -> SubagentsOutput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subagents_type_0 = SubagentsOutput.from_dict(data)

                return subagents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SubagentsOutput | Omit | None, data)

        subagents = _parse_subagents(d.pop("subagents", OMIT))

        def _parse_tool_search(data: object) -> NativeToolSearch | ToolSearch | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tool_search_type_0 = ToolSearch.from_dict(data)

                return tool_search_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tool_search_type_1 = NativeToolSearch.from_dict(data)

                return tool_search_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NativeToolSearch | ToolSearch | Omit | None, data)

        tool_search = _parse_tool_search(d.pop("tool_search", OMIT))

        def _parse_toolsets(data: object) -> AgentOverrideOutputToolsetsType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                toolsets_type_0 = AgentOverrideOutputToolsetsType0.from_dict(data)

                return toolsets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentOverrideOutputToolsetsType0 | Omit | None, data)

        toolsets = _parse_toolsets(d.pop("toolsets", OMIT))

        agent_override_output = cls(
            builtin_skills=builtin_skills,
            client_tools=client_tools,
            connection_tools=connection_tools,
            instructions=instructions,
            lazy_environment=lazy_environment,
            media_understanding=media_understanding,
            model=model,
            model_characteristics=model_characteristics,
            model_settings=model_settings,
            output_spec=output_spec,
            plugins=plugins,
            retries=retries,
            reviewer=reviewer,
            skill_policy=skill_policy,
            skill_sync=skill_sync,
            skills=skills,
            subagents=subagents,
            tool_search=tool_search,
            toolsets=toolsets,
        )

        return agent_override_output
