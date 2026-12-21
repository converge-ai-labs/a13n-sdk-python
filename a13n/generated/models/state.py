from enum import StrEnum


class State(StrEnum):
    CHANGED = "changed"
    DISABLED = "disabled"
    DISCOVERY_FAILED = "discovery_failed"
    NOT_READY = "not_ready"
    RELOAD_REQUESTED = "reload_requested"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "State | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
