from enum import StrEnum


class ConnectorEventState(StrEnum):
    FAILED = "failed"
    IGNORED = "ignored"
    PENDING = "pending"
    STORED = "stored"
    SUBMITTED = "submitted"
    UNMATCHED = "unmatched"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ConnectorEventState | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
