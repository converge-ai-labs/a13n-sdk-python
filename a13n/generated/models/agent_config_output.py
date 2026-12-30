from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.agent_config_output_lazy_environment_type_0 import AgentConfigOutputLazyEnvironmentType0
from ..models.private_network_access import PrivateNetworkAccess
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.agent_config_output_model_settings import AgentConfigOutputModelSettings
    from ..models.agent_config_output_toolsets import AgentConfigOutputToolsets
    from ..models.agent_model_characteristics import AgentModelCharacteristics
    from ..models.agent_reviewer import AgentReviewer
    from ..models.background_compaction_policy import BackgroundCompactionPolicy
    from ..models.client_tool_definition import ClientToolDefinition
    from ..models.connection_selection import ConnectionSelection
    from ..models.execution_override import ExecutionOverride
    from ..models.file_understanding_policy import FileUnderstandingPolicy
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
    from ..models.skill_policy import SkillPolicy
    from ..models.skill_selection import SkillSelection
    from ..models.subagents_output import SubagentsOutput
    from ..models.tool_search import ToolSearch


T = TypeVar("T", bound="AgentConfigOutput")


@_attrs_define(repr=False)
class AgentConfigOutput:
    """
    Attributes:
        model (str):
        async_user_questions (bool | Omit):
        background_compaction (BackgroundCompactionPolicy | Omit): Host-selected overlap policy, separate from the
            common compaction trigger.
        builtin_skills (list[Literal['platform-operations']] | Omit):
        client_tools (list[ClientToolDefinition] | Omit):
        connection_tools (list[ConnectionSelection] | Omit):
        default_environment_id (None | str | Omit):
        default_environment_template_id (None | str | Omit):
        default_session_configuration (None | SessionConfiguration | Omit):
        execution (ExecutionOverride | None | Omit):
        file_understanding (FileUnderstandingPolicy | None | Omit):
        instructions (str | Omit):
        lazy_environment (AgentConfigOutputLazyEnvironmentType0 | bool | Omit):
        media_understanding (MediaUnderstandingSelection | Omit): The model, by key, describing each media kind a model
            cannot read; a kind without one is unavailable.
        memory (SessionMemorySettings | Omit): Participation and complete Space selection; policy belongs to each
            Space.
        memory_mounts (list[MemoryMount] | Omit):
        model_characteristics (AgentModelCharacteristics | Omit): The agent's context policy, layered over what the
            model declares.
        model_settings (AgentConfigOutputModelSettings | Omit):
        output_spec (None | OutputSpec | Omit):
        plugins (list[PluginSelection] | Omit):
        respect_mcp_annotations (bool | Omit):
        retries (None | RetryConfig | Omit):
        reviewer (AgentReviewer | None | Omit):
        skill_policy (None | SkillPolicy | Omit):
        skill_sync (IsolatedSkillSync | SharedSkillSync | Omit):
        skills (list[SkillSelection] | Omit):
        subagents (SubagentsOutput | Omit):
        summarize (bool | Omit):
        tool_search (NativeToolSearch | None | ToolSearch | Omit):
        toolsets (AgentConfigOutputToolsets | Omit):
        user_questions (bool | Omit):
        compaction_model (None | str | Omit):
        private_network_access (None | PrivateNetworkAccess | Omit):
        reference_duplicate_images (bool | Omit):
    """

    model: str
    async_user_questions: bool | Omit = OMIT
    background_compaction: BackgroundCompactionPolicy | Omit = OMIT
    builtin_skills: list[Literal["platform-operations"]] | Omit = OMIT
    client_tools: list[ClientToolDefinition] | Omit = OMIT
    connection_tools: list[ConnectionSelection] | Omit = OMIT
    default_environment_id: str | Omit | None = OMIT
    default_environment_template_id: str | Omit | None = OMIT
    default_session_configuration: SessionConfiguration | Omit | None = OMIT
    execution: ExecutionOverride | Omit | None = OMIT
    file_understanding: FileUnderstandingPolicy | Omit | None = OMIT
    instructions: str | Omit = OMIT
    lazy_environment: AgentConfigOutputLazyEnvironmentType0 | bool | Omit = OMIT
    media_understanding: MediaUnderstandingSelection | Omit = OMIT
    memory: SessionMemorySettings | Omit = OMIT
    memory_mounts: list[MemoryMount] | Omit = OMIT
    model_characteristics: AgentModelCharacteristics | Omit = OMIT
    model_settings: AgentConfigOutputModelSettings | Omit = OMIT
    output_spec: OutputSpec | Omit | None = OMIT
    plugins: list[PluginSelection] | Omit = OMIT
    respect_mcp_annotations: bool | Omit = OMIT
    retries: RetryConfig | Omit | None = OMIT
    reviewer: AgentReviewer | Omit | None = OMIT
    skill_policy: SkillPolicy | Omit | None = OMIT
    skill_sync: IsolatedSkillSync | SharedSkillSync | Omit = OMIT
    skills: list[SkillSelection] | Omit = OMIT
    subagents: SubagentsOutput | Omit = OMIT
    summarize: bool | Omit = OMIT
    tool_search: NativeToolSearch | ToolSearch | Omit | None = OMIT
    toolsets: AgentConfigOutputToolsets | Omit = OMIT
    user_questions: bool | Omit = OMIT
    compaction_model: str | Omit | None = OMIT
    private_network_access: PrivateNetworkAccess | Omit | None = OMIT
    reference_duplicate_images: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_reviewer import AgentReviewer
        from ..models.execution_override import ExecutionOverride
        from ..models.file_understanding_policy import FileUnderstandingPolicy
        from ..models.native_tool_search import NativeToolSearch
        from ..models.output_spec import OutputSpec
        from ..models.retry_config import RetryConfig
        from ..models.session_configuration import SessionConfiguration
        from ..models.shared_skill_sync import SharedSkillSync
        from ..models.skill_policy import SkillPolicy
        from ..models.tool_search import ToolSearch

        model = self.model

        async_user_questions = self.async_user_questions

        background_compaction: dict[str, Any] | Omit = OMIT
        if not isinstance(self.background_compaction, Omit):
            background_compaction = self.background_compaction.to_dict()

        builtin_skills: list[Literal["platform-operations"]] | Omit = OMIT
        if not isinstance(self.builtin_skills, Omit):
            builtin_skills = self.builtin_skills

        client_tools: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.client_tools, Omit):
            client_tools = []
            for client_tools_item_data in self.client_tools:
                client_tools_item = client_tools_item_data.to_dict()
                client_tools.append(client_tools_item)

        connection_tools: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.connection_tools, Omit):
            connection_tools = []
            for connection_tools_item_data in self.connection_tools:
                connection_tools_item = connection_tools_item_data.to_dict()
                connection_tools.append(connection_tools_item)

        default_environment_id: str | Omit | None
        if isinstance(self.default_environment_id, Omit):
            default_environment_id = OMIT
        else:
            default_environment_id = self.default_environment_id

        default_environment_template_id: str | Omit | None
        if isinstance(self.default_environment_template_id, Omit):
            default_environment_template_id = OMIT
        else:
            default_environment_template_id = self.default_environment_template_id

        default_session_configuration: dict[str, Any] | Omit | None
        if isinstance(self.default_session_configuration, Omit):
            default_session_configuration = OMIT
        elif isinstance(self.default_session_configuration, SessionConfiguration):
            default_session_configuration = self.default_session_configuration.to_dict()
        else:
            default_session_configuration = self.default_session_configuration

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        file_understanding: dict[str, Any] | Omit | None
        if isinstance(self.file_understanding, Omit):
            file_understanding = OMIT
        elif isinstance(self.file_understanding, FileUnderstandingPolicy):
            file_understanding = self.file_understanding.to_dict()
        else:
            file_understanding = self.file_understanding

        instructions = self.instructions

        lazy_environment: bool | str | Omit
        if isinstance(self.lazy_environment, Omit):
            lazy_environment = OMIT
        elif isinstance(self.lazy_environment, AgentConfigOutputLazyEnvironmentType0):
            lazy_environment = self.lazy_environment.value
        else:
            lazy_environment = self.lazy_environment

        media_understanding: dict[str, Any] | Omit = OMIT
        if not isinstance(self.media_understanding, Omit):
            media_understanding = self.media_understanding.to_dict()

        memory: dict[str, Any] | Omit = OMIT
        if not isinstance(self.memory, Omit):
            memory = self.memory.to_dict()

        memory_mounts: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.memory_mounts, Omit):
            memory_mounts = []
            for memory_mounts_item_data in self.memory_mounts:
                memory_mounts_item = memory_mounts_item_data.to_dict()
                memory_mounts.append(memory_mounts_item)

        model_characteristics: dict[str, Any] | Omit = OMIT
        if not isinstance(self.model_characteristics, Omit):
            model_characteristics = self.model_characteristics.to_dict()

        model_settings: dict[str, Any] | Omit = OMIT
        if not isinstance(self.model_settings, Omit):
            model_settings = self.model_settings.to_dict()

        output_spec: dict[str, Any] | Omit | None
        if isinstance(self.output_spec, Omit):
            output_spec = OMIT
        elif isinstance(self.output_spec, OutputSpec):
            output_spec = self.output_spec.to_dict()
        else:
            output_spec = self.output_spec

        plugins: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.plugins, Omit):
            plugins = []
            for plugins_item_data in self.plugins:
                plugins_item = plugins_item_data.to_dict()
                plugins.append(plugins_item)

        respect_mcp_annotations = self.respect_mcp_annotations

        retries: dict[str, Any] | Omit | None
        if isinstance(self.retries, Omit):
            retries = OMIT
        elif isinstance(self.retries, RetryConfig):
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

        skill_sync: dict[str, Any] | Omit
        if isinstance(self.skill_sync, Omit):
            skill_sync = OMIT
        elif isinstance(self.skill_sync, SharedSkillSync):
            skill_sync = self.skill_sync.to_dict()
        else:
            skill_sync = self.skill_sync.to_dict()

        skills: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.skills, Omit):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        subagents: dict[str, Any] | Omit = OMIT
        if not isinstance(self.subagents, Omit):
            subagents = self.subagents.to_dict()

        summarize = self.summarize

        tool_search: dict[str, Any] | Omit | None
        if isinstance(self.tool_search, Omit):
            tool_search = OMIT
        elif isinstance(self.tool_search, ToolSearch):
            tool_search = self.tool_search.to_dict()
        elif isinstance(self.tool_search, NativeToolSearch):
            tool_search = self.tool_search.to_dict()
        else:
            tool_search = self.tool_search

        toolsets: dict[str, Any] | Omit = OMIT
        if not isinstance(self.toolsets, Omit):
            toolsets = self.toolsets.to_dict()

        user_questions = self.user_questions

        compaction_model: str | Omit | None
        if isinstance(self.compaction_model, Omit):
            compaction_model = OMIT
        else:
            compaction_model = self.compaction_model

        private_network_access: str | Omit | None
        if isinstance(self.private_network_access, Omit):
            private_network_access = OMIT
        elif isinstance(self.private_network_access, PrivateNetworkAccess):
            private_network_access = self.private_network_access.value
        else:
            private_network_access = self.private_network_access

        reference_duplicate_images = self.reference_duplicate_images

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
            }
        )
        if async_user_questions is not OMIT:
            field_dict["async_user_questions"] = async_user_questions
        if background_compaction is not OMIT:
            field_dict["background_compaction"] = background_compaction
        if builtin_skills is not OMIT:
            field_dict["builtin_skills"] = builtin_skills
        if client_tools is not OMIT:
            field_dict["client_tools"] = client_tools
        if connection_tools is not OMIT:
            field_dict["connection_tools"] = connection_tools
        if default_environment_id is not OMIT:
            field_dict["default_environment_id"] = default_environment_id
        if default_environment_template_id is not OMIT:
            field_dict["default_environment_template_id"] = default_environment_template_id
        if default_session_configuration is not OMIT:
            field_dict["default_session_configuration"] = default_session_configuration
        if execution is not OMIT:
            field_dict["execution"] = execution
        if file_understanding is not OMIT:
            field_dict["file_understanding"] = file_understanding
        if instructions is not OMIT:
            field_dict["instructions"] = instructions
        if lazy_environment is not OMIT:
            field_dict["lazy_environment"] = lazy_environment
        if media_understanding is not OMIT:
            field_dict["media_understanding"] = media_understanding
        if memory is not OMIT:
            field_dict["memory"] = memory
        if memory_mounts is not OMIT:
            field_dict["memory_mounts"] = memory_mounts
        if model_characteristics is not OMIT:
            field_dict["model_characteristics"] = model_characteristics
        if model_settings is not OMIT:
            field_dict["model_settings"] = model_settings
        if output_spec is not OMIT:
            field_dict["output_spec"] = output_spec
        if plugins is not OMIT:
            field_dict["plugins"] = plugins
        if respect_mcp_annotations is not OMIT:
            field_dict["respect_mcp_annotations"] = respect_mcp_annotations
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
        if summarize is not OMIT:
            field_dict["summarize"] = summarize
        if tool_search is not OMIT:
            field_dict["tool_search"] = tool_search
        if toolsets is not OMIT:
            field_dict["toolsets"] = toolsets
        if user_questions is not OMIT:
            field_dict["user_questions"] = user_questions
        if compaction_model is not OMIT:
            field_dict["compaction_model"] = compaction_model
        if private_network_access is not OMIT:
            field_dict["private_network_access"] = private_network_access
        if reference_duplicate_images is not OMIT:
            field_dict["reference_duplicate_images"] = reference_duplicate_images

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
        from ..models.file_understanding_policy import FileUnderstandingPolicy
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
        from ..models.skill_policy import SkillPolicy
        from ..models.skill_selection import SkillSelection
        from ..models.subagents_output import SubagentsOutput
        from ..models.tool_search import ToolSearch

        d = dict(src_dict)
        model = d.pop("model")

        async_user_questions = d.pop("async_user_questions", OMIT)

        _background_compaction = d.pop("background_compaction", OMIT)
        background_compaction: BackgroundCompactionPolicy | Omit
        if isinstance(_background_compaction, Omit):
            background_compaction = OMIT
        else:
            background_compaction = BackgroundCompactionPolicy.from_dict(_background_compaction)

        _builtin_skills = d.pop("builtin_skills", OMIT)
        builtin_skills: list[Literal["platform-operations"]] | Omit = OMIT
        if _builtin_skills is not OMIT:
            builtin_skills = []
            for builtin_skills_item_data in _builtin_skills:
                builtin_skills_item = builtin_skills_item_data
                if builtin_skills_item != "platform-operations" or type(builtin_skills_item) is not str:
                    raise ValueError("builtin_skills_item does not match its Service const")
                builtin_skills_item = cast(Literal["platform-operations"], builtin_skills_item)
                builtin_skills.append(builtin_skills_item)

        _client_tools = d.pop("client_tools", OMIT)
        client_tools: list[ClientToolDefinition] | Omit = OMIT
        if _client_tools is not OMIT:
            client_tools = []
            for client_tools_item_data in _client_tools:
                client_tools_item = ClientToolDefinition.from_dict(client_tools_item_data)

                client_tools.append(client_tools_item)

        _connection_tools = d.pop("connection_tools", OMIT)
        connection_tools: list[ConnectionSelection] | Omit = OMIT
        if _connection_tools is not OMIT:
            connection_tools = []
            for connection_tools_item_data in _connection_tools:
                connection_tools_item = ConnectionSelection.from_dict(connection_tools_item_data)

                connection_tools.append(connection_tools_item)

        def _parse_default_environment_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        default_environment_id = _parse_default_environment_id(d.pop("default_environment_id", OMIT))

        def _parse_default_environment_template_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        default_environment_template_id = _parse_default_environment_template_id(
            d.pop("default_environment_template_id", OMIT)
        )

        def _parse_default_session_configuration(data: object) -> SessionConfiguration | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            default_session_configuration_type_0 = SessionConfiguration.from_dict(data)

            return default_session_configuration_type_0

        default_session_configuration = _parse_default_session_configuration(
            d.pop("default_session_configuration", OMIT)
        )

        def _parse_execution(data: object) -> ExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            execution_type_0 = ExecutionOverride.from_dict(data)

            return execution_type_0

        execution = _parse_execution(d.pop("execution", OMIT))

        def _parse_file_understanding(data: object) -> FileUnderstandingPolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            file_understanding_type_0 = FileUnderstandingPolicy.from_dict(data)

            return file_understanding_type_0

        file_understanding = _parse_file_understanding(d.pop("file_understanding", OMIT))

        instructions = d.pop("instructions", OMIT)

        def _parse_lazy_environment(data: object) -> AgentConfigOutputLazyEnvironmentType0 | bool | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "af13c62bd7c5")
            if branch == 0:
                if not isinstance(data, str):
                    raise ValueError("Value does not match its Service union branch")
                lazy_environment_type_0 = AgentConfigOutputLazyEnvironmentType0(data)

                return lazy_environment_type_0
            if branch == 1:
                return cast(bool, data)
            raise ValueError("Value does not match its Service union branch")

        lazy_environment = _parse_lazy_environment(d.pop("lazy_environment", OMIT))

        _media_understanding = d.pop("media_understanding", OMIT)
        media_understanding: MediaUnderstandingSelection | Omit
        if isinstance(_media_understanding, Omit):
            media_understanding = OMIT
        else:
            media_understanding = MediaUnderstandingSelection.from_dict(_media_understanding)

        _memory = d.pop("memory", OMIT)
        memory: SessionMemorySettings | Omit
        if isinstance(_memory, Omit):
            memory = OMIT
        else:
            memory = SessionMemorySettings.from_dict(_memory)

        _memory_mounts = d.pop("memory_mounts", OMIT)
        memory_mounts: list[MemoryMount] | Omit = OMIT
        if _memory_mounts is not OMIT:
            memory_mounts = []
            for memory_mounts_item_data in _memory_mounts:
                memory_mounts_item = MemoryMount.from_dict(memory_mounts_item_data)

                memory_mounts.append(memory_mounts_item)

        _model_characteristics = d.pop("model_characteristics", OMIT)
        model_characteristics: AgentModelCharacteristics | Omit
        if isinstance(_model_characteristics, Omit):
            model_characteristics = OMIT
        else:
            model_characteristics = AgentModelCharacteristics.from_dict(_model_characteristics)

        _model_settings = d.pop("model_settings", OMIT)
        model_settings: AgentConfigOutputModelSettings | Omit
        if isinstance(_model_settings, Omit):
            model_settings = OMIT
        else:
            model_settings = AgentConfigOutputModelSettings.from_dict(_model_settings)

        def _parse_output_spec(data: object) -> OutputSpec | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            output_spec_type_0 = OutputSpec.from_dict(data)

            return output_spec_type_0

        output_spec = _parse_output_spec(d.pop("output_spec", OMIT))

        _plugins = d.pop("plugins", OMIT)
        plugins: list[PluginSelection] | Omit = OMIT
        if _plugins is not OMIT:
            plugins = []
            for plugins_item_data in _plugins:
                plugins_item = PluginSelection.from_dict(plugins_item_data)

                plugins.append(plugins_item)

        respect_mcp_annotations = d.pop("respect_mcp_annotations", OMIT)

        def _parse_retries(data: object) -> RetryConfig | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            retries_type_0 = RetryConfig.from_dict(data)

            return retries_type_0

        retries = _parse_retries(d.pop("retries", OMIT))

        def _parse_reviewer(data: object) -> AgentReviewer | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            reviewer_type_0 = AgentReviewer.from_dict(data)

            return reviewer_type_0

        reviewer = _parse_reviewer(d.pop("reviewer", OMIT))

        def _parse_skill_policy(data: object) -> SkillPolicy | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            skill_policy_type_0 = SkillPolicy.from_dict(data)

            return skill_policy_type_0

        skill_policy = _parse_skill_policy(d.pop("skill_policy", OMIT))

        def _parse_skill_sync(data: object) -> IsolatedSkillSync | SharedSkillSync | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "22ad7752c730")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                skill_sync_type_0 = SharedSkillSync.from_dict(data)

                return skill_sync_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                skill_sync_type_1 = IsolatedSkillSync.from_dict(data)

                return skill_sync_type_1
            raise ValueError("Value does not match its Service union branch")

        skill_sync = _parse_skill_sync(d.pop("skill_sync", OMIT))

        _skills = d.pop("skills", OMIT)
        skills: list[SkillSelection] | Omit = OMIT
        if _skills is not OMIT:
            skills = []
            for skills_item_data in _skills:
                skills_item = SkillSelection.from_dict(skills_item_data)

                skills.append(skills_item)

        _subagents = d.pop("subagents", OMIT)
        subagents: SubagentsOutput | Omit
        if isinstance(_subagents, Omit):
            subagents = OMIT
        else:
            subagents = SubagentsOutput.from_dict(_subagents)

        summarize = d.pop("summarize", OMIT)

        def _parse_tool_search(data: object) -> NativeToolSearch | ToolSearch | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "d826ca4a3804")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                tool_search_type_0 = ToolSearch.from_dict(data)

                return tool_search_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                tool_search_type_1 = NativeToolSearch.from_dict(data)

                return tool_search_type_1
            raise ValueError("Value does not match its Service union branch")

        tool_search = _parse_tool_search(d.pop("tool_search", OMIT))

        _toolsets = d.pop("toolsets", OMIT)
        toolsets: AgentConfigOutputToolsets | Omit
        if isinstance(_toolsets, Omit):
            toolsets = OMIT
        else:
            toolsets = AgentConfigOutputToolsets.from_dict(_toolsets)

        user_questions = d.pop("user_questions", OMIT)

        def _parse_compaction_model(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        compaction_model = _parse_compaction_model(d.pop("compaction_model", OMIT))

        def _parse_private_network_access(data: object) -> PrivateNetworkAccess | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, str):
                raise ValueError("Value does not match its Service union branch")
            private_network_access_type_0 = PrivateNetworkAccess(data)

            return private_network_access_type_0

        private_network_access = _parse_private_network_access(d.pop("private_network_access", OMIT))

        reference_duplicate_images = d.pop("reference_duplicate_images", OMIT)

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
            file_understanding=file_understanding,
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
            skill_policy=skill_policy,
            skill_sync=skill_sync,
            skills=skills,
            subagents=subagents,
            summarize=summarize,
            tool_search=tool_search,
            toolsets=toolsets,
            user_questions=user_questions,
            compaction_model=compaction_model,
            private_network_access=private_network_access,
            reference_duplicate_images=reference_duplicate_images,
        )

        return agent_config_output
