from enum import StrEnum


class Status(StrEnum):
    CAPACITY = "capacity"
    DISABLED = "disabled"
    NOT_READY = "not_ready"
    OFFLINE = "offline"
    READY = "ready"
    STALE = "stale"
    UNSUPPORTED = "unsupported"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Status | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
