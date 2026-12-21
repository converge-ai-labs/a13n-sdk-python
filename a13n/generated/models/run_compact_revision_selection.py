from enum import StrEnum


class RunCompactRevisionSelection(StrEnum):
    DEFAULT = "default"
    INHERITED = "inherited"
    PINNED = "pinned"
    SNAPSHOT = "snapshot"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "RunCompactRevisionSelection | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
