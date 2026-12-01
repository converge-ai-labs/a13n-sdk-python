from enum import StrEnum


class MemorySourceStatus(StrEnum):
    CHANGES = "changes"
    FAILED = "failed"
    FULL = "full"
    OMITTED = "omitted"
    RECALLED = "recalled"
    TIMEOUT = "timeout"
    UNAVAILABLE = "unavailable"
    UNCHANGED = "unchanged"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "MemorySourceStatus | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
