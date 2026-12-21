from enum import StrEnum


class DeploymentStatus(StrEnum):
    DEPLOYING = "deploying"
    NEEDS_ATTENTION = "needs_attention"
    READY = "ready"
    RETIRED = "retired"
    RETIRING = "retiring"
    UPGRADING = "upgrading"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "DeploymentStatus | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
