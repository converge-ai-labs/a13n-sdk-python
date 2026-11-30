from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.agent_config_output_lazy_environment_type_0 import AgentConfigOutputLazyEnvironmentType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_config_output_model_settings import AgentConfigOutputModelSettings
    from ..models.agent_config_output_toolsets import AgentConfigOutputToolsets
    from ..models.agent_model_characteristics import AgentModelCharacteristics
    from ..models.agent_reviewer import AgentReviewer
    from ..models.background_compaction_policy import BackgroundCompactionPolicy
    from ..models.client_tool_definition import ClientToolDefinition
    from ..models.connection_selection import ConnectionSelection
    from ..models.execution_override import ExecutionOverride
    from ..models.isolated_skill_sync import IsolatedSkillSync
    from ..models.media_understanding_selection import MediaUnderstandingSelection
    from ..models.memory_mount import MemoryMount
    from ..models.native_tool_search import NativeToolSearch
    from ..models.output_spec import OutputSpec
    from ..models.plugin_selection import PluginSelection
    from ..models.retry_config import RetryConfig
    from ..models.session_configuration import SessionConfiguration
    from ..models.session_memory_settings import SessionMemorySettings
    from ..models.shared_skill_sync import SharedSkillSync
    from ..models.skill_selection import SkillSelection
    from ..models.subagents_output import SubagentsOutput
    from ..models.tool_search import ToolSearch


T = TypeVar("T", bound="AgentConfigOutput")


@_attrs_define(repr=False)
class AgentConfigOutput:
    """
    Attributes:
        model (str):
        async_user_questions (bool | Unset):
        background_compaction (BackgroundCompactionPolicy | Unset): Host-selected overlap policy, separate from the
            common compaction trigger.
        builtin_skills (list[Literal['platform-operations']] | Unset):
        client_tools (list[ClientToolDefinition] | Unset):
        connection_tools (list[ConnectionSelection] | Unset):
        default_environment_id (None | str | Unset):
        default_environment_template_id (None | str | Unset):
        default_session_configuration (None | SessionConfiguration | Unset):
        execution (ExecutionOverride | None | Unset):
        instructions (str | Unset):
        lazy_environment (AgentConfigOutputLazyEnvironmentType0 | bool | Unset):
        media_understanding (MediaUnderstandingSelection | Unset): The model, by key, describing each media kind a model
            cannot read; a kind without one is unavailable.
        memory (SessionMemorySettings | Unset): Participation and complete Space selection; policy belongs to each
            Space.
        memory_mounts (list[MemoryMount] | Unset):
        model_characteristics (AgentModelCharacteristics | Unset): The agent's context policy, layered over what the
            model declares.
        model_settings (AgentConfigOutputModelSettings | Unset):
        output_spec (None | OutputSpec | Unset):
        plugins (list[PluginSelection] | Unset):
        respect_mcp_annotations (bool | Unset):
        retries (None | RetryConfig | Unset):
        reviewer (AgentReviewer | None | Unset):
        skill_sync (IsolatedSkillSync | SharedSkillSync | Unset):
        skills (list[SkillSelection] | Unset):
        subagents (SubagentsOutput | Unset):
        summarize (bool | Unset):
        tool_search (NativeToolSearch | None | ToolSearch | Unset):
        toolsets (AgentConfigOutputToolsets | Unset):
        user_questions (bool | Unset):
    """

    model: str
    async_user_questions: bool | Unset = UNSET
    background_compaction: BackgroundCompactionPolicy | Unset = UNSET
    builtin_skills: list[Literal["platform-operations"]] | Unset = UNSET
    client_tools: list[ClientToolDefinition] | Unset = UNSET
    connection_tools: list[ConnectionSelection] | Unset = UNSET
    default_environment_id: str | Unset | None = UNSET
    default_environment_template_id: str | Unset | None = UNSET
    default_session_configuration: SessionConfiguration | Unset | None = UNSET
    execution: ExecutionOverride | Unset | None = UNSET
    instructions: str | Unset = UNSET
    lazy_environment: AgentConfigOutputLazyEnvironmentType0 | bool | Unset = UNSET
    media_understanding: MediaUnderstandingSelection | Unset = UNSET
    memory: SessionMemorySettings | Unset = UNSET
    memory_mounts: list[MemoryMount] | Unset = UNSET
    model_characteristics: AgentModelCharacteristics | Unset = UNSET
    model_settings: AgentConfigOutputModelSettings | Unset = UNSET
    output_spec: OutputSpec | Unset | None = UNSET
    plugins: list[PluginSelection] | Unset = UNSET
    respect_mcp_annotations: bool | Unset = UNSET
    retries: RetryConfig | Unset | None = UNSET
    reviewer: AgentReviewer | Unset | None = UNSET
    skill_sync: IsolatedSkillSync | SharedSkillSync | Unset = UNSET
    skills: list[SkillSelection] | Unset = UNSET
    subagents: SubagentsOutput | Unset = UNSET
    summarize: bool | Unset = UNSET
    tool_search: NativeToolSearch | ToolSearch | Unset | None = UNSET
    toolsets: AgentConfigOutputToolsets | Unset = UNSET
    user_questions: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_reviewer import AgentReviewer
        from ..models.execution_override import ExecutionOverride
        from ..models.native_tool_search import NativeToolSearch
        from ..models.output_spec import OutputSpec
        from ..models.retry_config import RetryConfig
        from ..models.session_configuration import SessionConfiguration
        from ..models.shared_skill_sync import SharedSkillSync
        from ..models.tool_search import ToolSearch

        model = self.model

        async_user_questions = self.async_user_questions

        background_compaction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.background_compaction, Unset):
            background_compaction = self.background_compaction.to_dict()

        builtin_skills: list[Literal["platform-operations"]] | Unset = UNSET
        if not isinstance(self.builtin_skills, Unset):
            builtin_skills = self.builtin_skills

        client_tools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.client_tools, Unset):
            client_tools = []
            for client_tools_item_data in self.client_tools:
                client_tools_item = client_tools_item_data.to_dict()
                client_tools.append(client_tools_item)

        connection_tools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connection_tools, Unset):
            connection_tools = []
            for connection_tools_item_data in self.connection_tools:
                connection_tools_item = connection_tools_item_data.to_dict()
                connection_tools.append(connection_tools_item)

        default_environment_id: str | Unset | None
        if isinstance(self.default_environment_id, Unset):
            default_environment_id = UNSET
        else:
            default_environment_id = self.default_environment_id

        default_environment_template_id: str | Unset | None
        if isinstance(self.default_environment_template_id, Unset):
            default_environment_template_id = UNSET
        else:
            default_environment_template_id = self.default_environment_template_id

        default_session_configuration: dict[str, Any] | Unset | None
        if isinstance(self.default_session_configuration, Unset):
            default_session_configuration = UNSET
        elif isinstance(self.default_session_configuration, SessionConfiguration):
            default_session_configuration = self.default_session_configuration.to_dict()
        else:
            default_session_configuration = self.default_session_configuration

        execution: dict[str, Any] | Unset | None
        if isinstance(self.execution, Unset):
            execution = UNSET
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        instructions = self.instructions

        lazy_environment: bool | str | Unset
        if isinstance(self.lazy_environment, Unset):
            lazy_environment = UNSET
        elif isinstance(self.lazy_environment, AgentConfigOutputLazyEnvironmentType0):
            lazy_environment = self.lazy_environment.value
        else:
            lazy_environment = self.lazy_environment

        media_understanding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media_understanding, Unset):
            media_understanding = self.media_understanding.to_dict()

        memory: dict[str, Any] | Unset = UNSET
        if not isinstance(self.memory, Unset):
            memory = self.memory.to_dict()

        memory_mounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.memory_mounts, Unset):
            memory_mounts = []
            for memory_mounts_item_data in self.memory_mounts:
                memory_mounts_item = memory_mounts_item_data.to_dict()
                memory_mounts.append(memory_mounts_item)

        model_characteristics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_characteristics, Unset):
            model_characteristics = self.model_characteristics.to_dict()

        model_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_settings, Unset):
            model_settings = self.model_settings.to_dict()

        output_spec: dict[str, Any] | Unset | None
        if isinstance(self.output_spec, Unset):
            output_spec = UNSET
        elif isinstance(self.output_spec, OutputSpec):
            output_spec = self.output_spec.to_dict()
        else:
            output_spec = self.output_spec

        plugins: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plugins, Unset):
            plugins = []
            for plugins_item_data in self.plugins:
                plugins_item = plugins_item_data.to_dict()
                plugins.append(plugins_item)

        respect_mcp_annotations = self.respect_mcp_annotations

        retries: dict[str, Any] | Unset | None
        if isinstance(self.retries, Unset):
            retries = UNSET
        elif isinstance(self.retries, RetryConfig):
            retries = self.retries.to_dict()
        else:
            retries = self.retries

        reviewer: dict[str, Any] | Unset | None
        if isinstance(self.reviewer, Unset):
            reviewer = UNSET
        elif isinstance(self.reviewer, AgentReviewer):
            reviewer = self.reviewer.to_dict()
        else:
            reviewer = self.reviewer

        skill_sync: dict[str, Any] | Unset
        if isinstance(self.skill_sync, Unset):
            skill_sync = UNSET
        elif isinstance(self.skill_sync, SharedSkillSync):
            skill_sync = self.skill_sync.to_dict()
        else:
            skill_sync = self.skill_sync.to_dict()

        skills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        subagents: dict[str, Any] | Unset = UNSET
        if not isinstance(self.subagents, Unset):
            subagents = self.subagents.to_dict()

        summarize = self.summarize

        tool_search: dict[str, Any] | Unset | None
        if isinstance(self.tool_search, Unset):
            tool_search = UNSET
        elif isinstance(self.tool_search, ToolSearch):
            tool_search = self.tool_search.to_dict()
        elif isinstance(self.tool_search, NativeToolSearch):
            tool_search = self.tool_search.to_dict()
        else:
            tool_search = self.tool_search

        toolsets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.toolsets, Unset):
            toolsets = self.toolsets.to_dict()

        user_questions = self.user_questions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
            }
        )
        if async_user_questions is not UNSET:
            field_dict["async_user_questions"] = async_user_questions
        if background_compaction is not UNSET:
            field_dict["background_compaction"] = background_compaction
        if builtin_skills is not UNSET:
            field_dict["builtin_skills"] = builtin_skills
        if client_tools is not UNSET:
            field_dict["client_tools"] = client_tools
        if connection_tools is not UNSET:
            field_dict["connection_tools"] = connection_tools
        if default_environment_id is not UNSET:
            field_dict["default_environment_id"] = default_environment_id
        if default_environment_template_id is not UNSET:
            field_dict["default_environment_template_id"] = default_environment_template_id
        if default_session_configuration is not UNSET:
            field_dict["default_session_configuration"] = default_session_configuration
        if execution is not UNSET:
            field_dict["execution"] = execution
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if lazy_environment is not UNSET:
            field_dict["lazy_environment"] = lazy_environment
        if media_understanding is not UNSET:
            field_dict["media_understanding"] = media_understanding
        if memory is not UNSET:
            field_dict["memory"] = memory
        if memory_mounts is not UNSET:
            field_dict["memory_mounts"] = memory_mounts
        if model_characteristics is not UNSET:
            field_dict["model_characteristics"] = model_characteristics
        if model_settings is not UNSET:
            field_dict["model_settings"] = model_settings
        if output_spec is not UNSET:
            field_dict["output_spec"] = output_spec
        if plugins is not UNSET:
            field_dict["plugins"] = plugins
        if respect_mcp_annotations is not UNSET:
            field_dict["respect_mcp_annotations"] = respect_mcp_annotations
        if retries is not UNSET:
            field_dict["retries"] = retries
        if reviewer is not UNSET:
            field_dict["reviewer"] = reviewer
        if skill_sync is not UNSET:
            field_dict["skill_sync"] = skill_sync
        if skills is not UNSET:
            field_dict["skills"] = skills
        if subagents is not UNSET:
            field_dict["subagents"] = subagents
        if summarize is not UNSET:
            field_dict["summarize"] = summarize
        if tool_search is not UNSET:
            field_dict["tool_search"] = tool_search
        if toolsets is not UNSET:
            field_dict["toolsets"] = toolsets
        if user_questions is not UNSET:
            field_dict["user_questions"] = user_questions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_output_model_settings import AgentConfigOutputModelSettings
        from ..models.agent_config_output_toolsets import AgentConfigOutputToolsets
        from ..models.agent_model_characteristics import AgentModelCharacteristics
        from ..models.agent_reviewer import AgentReviewer
        from ..models.background_compaction_policy import BackgroundCompactionPolicy
        from ..models.client_tool_definition import ClientToolDefinition
        from ..models.connection_selection import ConnectionSelection
        from ..models.execution_override import ExecutionOverride
        from ..models.isolated_skill_sync import IsolatedSkillSync
        from ..models.media_understanding_selection import MediaUnderstandingSelection
        from ..models.memory_mount import MemoryMount
        from ..models.native_tool_search import NativeToolSearch
        from ..models.output_spec import OutputSpec
        from ..models.plugin_selection import PluginSelection
        from ..models.retry_config import RetryConfig
        from ..models.session_configuration import SessionConfiguration
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.shared_skill_sync import SharedSkillSync
        from ..models.skill_selection import SkillSelection
        from ..models.subagents_output import SubagentsOutput
        from ..models.tool_search import ToolSearch

        d = dict(src_dict)
        model = d.pop("model")

        async_user_questions = d.pop("async_user_questions", UNSET)

        _background_compaction = d.pop("background_compaction", UNSET)
        background_compaction: BackgroundCompactionPolicy | Unset
        if isinstance(_background_compaction, Unset):
            background_compaction = UNSET
        else:
            background_compaction = BackgroundCompactionPolicy.from_dict(_background_compaction)

        _builtin_skills = d.pop("builtin_skills", UNSET)
        builtin_skills: list[Literal["platform-operations"]] | Unset = UNSET
        if _builtin_skills is not UNSET:
            builtin_skills = []
            for builtin_skills_item_data in _builtin_skills:
                builtin_skills_item = cast(Literal["platform-operations"], builtin_skills_item_data)
                if builtin_skills_item != "platform-operations":
                    raise ValueError(
                        f"builtin_skills_item must match const 'platform-operations', got '{builtin_skills_item}'"
                    )
                builtin_skills.append(builtin_skills_item)

        _client_tools = d.pop("client_tools", UNSET)
        client_tools: list[ClientToolDefinition] | Unset = UNSET
        if _client_tools is not UNSET:
            client_tools = []
            for client_tools_item_data in _client_tools:
                client_tools_item = ClientToolDefinition.from_dict(client_tools_item_data)

                client_tools.append(client_tools_item)

        _connection_tools = d.pop("connection_tools", UNSET)
        connection_tools: list[ConnectionSelection] | Unset = UNSET
        if _connection_tools is not UNSET:
            connection_tools = []
            for connection_tools_item_data in _connection_tools:
                connection_tools_item = ConnectionSelection.from_dict(connection_tools_item_data)

                connection_tools.append(connection_tools_item)

        def _parse_default_environment_id(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        default_environment_id = _parse_default_environment_id(d.pop("default_environment_id", UNSET))

        def _parse_default_environment_template_id(data: object) -> str | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(str | Unset | None, data)

        default_environment_template_id = _parse_default_environment_template_id(
            d.pop("default_environment_template_id", UNSET)
        )

        def _parse_default_session_configuration(data: object) -> SessionConfiguration | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                default_session_configuration_type_0 = SessionConfiguration.from_dict(data)

                return default_session_configuration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionConfiguration | Unset | None, data)

        default_session_configuration = _parse_default_session_configuration(
            d.pop("default_session_configuration", UNSET)
        )

        def _parse_execution(data: object) -> ExecutionOverride | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                execution_type_0 = ExecutionOverride.from_dict(data)

                return execution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionOverride | Unset | None, data)

        execution = _parse_execution(d.pop("execution", UNSET))

        instructions = d.pop("instructions", UNSET)

        def _parse_lazy_environment(data: object) -> AgentConfigOutputLazyEnvironmentType0 | bool | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lazy_environment_type_0 = AgentConfigOutputLazyEnvironmentType0(data)

                return lazy_environment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentConfigOutputLazyEnvironmentType0 | bool | Unset, data)

        lazy_environment = _parse_lazy_environment(d.pop("lazy_environment", UNSET))

        _media_understanding = d.pop("media_understanding", UNSET)
        media_understanding: MediaUnderstandingSelection | Unset
        if isinstance(_media_understanding, Unset):
            media_understanding = UNSET
        else:
            media_understanding = MediaUnderstandingSelection.from_dict(_media_understanding)

        _memory = d.pop("memory", UNSET)
        memory: SessionMemorySettings | Unset
        if isinstance(_memory, Unset):
            memory = UNSET
        else:
            memory = SessionMemorySettings.from_dict(_memory)

        _memory_mounts = d.pop("memory_mounts", UNSET)
        memory_mounts: list[MemoryMount] | Unset = UNSET
        if _memory_mounts is not UNSET:
            memory_mounts = []
            for memory_mounts_item_data in _memory_mounts:
                memory_mounts_item = MemoryMount.from_dict(memory_mounts_item_data)

                memory_mounts.append(memory_mounts_item)

        _model_characteristics = d.pop("model_characteristics", UNSET)
        model_characteristics: AgentModelCharacteristics | Unset
        if isinstance(_model_characteristics, Unset):
            model_characteristics = UNSET
        else:
            model_characteristics = AgentModelCharacteristics.from_dict(_model_characteristics)

        _model_settings = d.pop("model_settings", UNSET)
        model_settings: AgentConfigOutputModelSettings | Unset
        if isinstance(_model_settings, Unset):
            model_settings = UNSET
        else:
            model_settings = AgentConfigOutputModelSettings.from_dict(_model_settings)

        def _parse_output_spec(data: object) -> OutputSpec | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_spec_type_0 = OutputSpec.from_dict(data)

                return output_spec_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(OutputSpec | Unset | None, data)

        output_spec = _parse_output_spec(d.pop("output_spec", UNSET))

        _plugins = d.pop("plugins", UNSET)
        plugins: list[PluginSelection] | Unset = UNSET
        if _plugins is not UNSET:
            plugins = []
            for plugins_item_data in _plugins:
                plugins_item = PluginSelection.from_dict(plugins_item_data)

                plugins.append(plugins_item)

        respect_mcp_annotations = d.pop("respect_mcp_annotations", UNSET)

        def _parse_retries(data: object) -> RetryConfig | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retries_type_0 = RetryConfig.from_dict(data)

                return retries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RetryConfig | Unset | None, data)

        retries = _parse_retries(d.pop("retries", UNSET))

        def _parse_reviewer(data: object) -> AgentReviewer | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reviewer_type_0 = AgentReviewer.from_dict(data)

                return reviewer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentReviewer | Unset | None, data)

        reviewer = _parse_reviewer(d.pop("reviewer", UNSET))

        def _parse_skill_sync(data: object) -> IsolatedSkillSync | SharedSkillSync | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                skill_sync_type_0 = SharedSkillSync.from_dict(data)

                return skill_sync_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            skill_sync_type_1 = IsolatedSkillSync.from_dict(data)

            return skill_sync_type_1

        skill_sync = _parse_skill_sync(d.pop("skill_sync", UNSET))

        _skills = d.pop("skills", UNSET)
        skills: list[SkillSelection] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = SkillSelection.from_dict(skills_item_data)

                skills.append(skills_item)

        _subagents = d.pop("subagents", UNSET)
        subagents: SubagentsOutput | Unset
        if isinstance(_subagents, Unset):
            subagents = UNSET
        else:
            subagents = SubagentsOutput.from_dict(_subagents)

        summarize = d.pop("summarize", UNSET)

        def _parse_tool_search(data: object) -> NativeToolSearch | ToolSearch | Unset | None:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            raise ValueError("Invalid nullable model value")

        tool_search = _parse_tool_search(d.pop("tool_search", UNSET))

        _toolsets = d.pop("toolsets", UNSET)
        toolsets: AgentConfigOutputToolsets | Unset
        if isinstance(_toolsets, Unset):
            toolsets = UNSET
        else:
            toolsets = AgentConfigOutputToolsets.from_dict(_toolsets)

        user_questions = d.pop("user_questions", UNSET)

        agent_config_output = cls(
            model=model,
            async_user_questions=async_user_questions,
            background_compaction=background_compaction,
            builtin_skills=builtin_skills,
            client_tools=client_tools,
            connection_tools=connection_tools,
            default_environment_id=default_environment_id,
            default_environment_template_id=default_environment_template_id,
            default_session_configuration=default_session_configuration,
            execution=execution,
            instructions=instructions,
            lazy_environment=lazy_environment,
            media_understanding=media_understanding,
            memory=memory,
            memory_mounts=memory_mounts,
            model_characteristics=model_characteristics,
            model_settings=model_settings,
            output_spec=output_spec,
            plugins=plugins,
            respect_mcp_annotations=respect_mcp_annotations,
            retries=retries,
            reviewer=reviewer,
            skill_sync=skill_sync,
            skills=skills,
            subagents=subagents,
            summarize=summarize,
            tool_search=tool_search,
            toolsets=toolsets,
            user_questions=user_questions,
        )

        return agent_config_output
