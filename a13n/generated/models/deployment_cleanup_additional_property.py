from enum import StrEnum


class DeploymentCleanupAdditionalProperty(StrEnum):
    NOT_CREATED = "not_created"
    PENDING = "pending"
    REMOVED = "removed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "DeploymentCleanupAdditionalProperty | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
