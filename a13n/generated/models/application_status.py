from enum import StrEnum


class ApplicationStatus(StrEnum):
    APPLIED = "applied"
    ON_CREATE = "on_create"
    ON_NEXT_USE = "on_next_use"
    PENDING = "pending"
    RETRY = "retry"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ApplicationStatus | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
