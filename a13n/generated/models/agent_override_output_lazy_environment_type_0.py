from enum import StrEnum


class AgentOverrideOutputLazyEnvironmentType0(StrEnum):
    EAGER = "eager"
    ON_DEMAND = "on_demand"
    WARMUP = "warmup"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "AgentOverrideOutputLazyEnvironmentType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
