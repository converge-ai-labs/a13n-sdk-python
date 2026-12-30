from enum import StrEnum


class CompareAgentRevisionsSection(StrEnum):
    ALL = "all"
    ASYNC_USER_QUESTIONS = "async_user_questions"
    BUILTIN_SKILLS = "builtin_skills"
    CLIENT_TOOLS = "client_tools"
    CONNECTION_TOOLS = "connection_tools"
    DEFAULT_ENVIRONMENT_ID = "default_environment_id"
    DEFAULT_ENVIRONMENT_TEMPLATE_ID = "default_environment_template_id"
    INSTRUCTIONS = "instructions"
    LAZY_ENVIRONMENT = "lazy_environment"
    MEDIA_UNDERSTANDING = "media_understanding"
    MEMORY = "memory"
    MEMORY_MOUNTS = "memory_mounts"
    MODEL = "model"
    MODEL_CHARACTERISTICS = "model_characteristics"
    MODEL_SETTINGS = "model_settings"
    OUTPUT_SPEC = "output_spec"
    PLUGINS = "plugins"
    REFERENCE_DUPLICATE_IMAGES = "reference_duplicate_images"
    RETRIES = "retries"
    REVIEWER = "reviewer"
    SKILLS = "skills"
    SKILL_POLICY = "skill_policy"
    SKILL_SYNC = "skill_sync"
    SUBAGENTS = "subagents"
    SUMMARIZE = "summarize"
    TOOLSETS = "toolsets"
    TOOL_SEARCH = "tool_search"
    USER_QUESTIONS = "user_questions"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "CompareAgentRevisionsSection | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
