from enum import StrEnum


class PlatformGroup(StrEnum):
    AGENTS = "agents"
    CONNECTIONS = "connections"
    EGRESS_CREDENTIALS = "egress_credentials"
    ENVIRONMENTS = "environments"
    ENVIRONMENT_TEMPLATES = "environment_templates"
    EXECUTION = "execution"
    EXECUTION_CONTROL = "execution_control"
    MODELS = "models"
    PROVIDERS = "providers"
    SCHEDULES = "schedules"
    SKILLS = "skills"
    SUBSCRIPTIONS = "subscriptions"
    USAGE = "usage"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "PlatformGroup | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
