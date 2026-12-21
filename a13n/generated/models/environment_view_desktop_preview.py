from enum import StrEnum


class EnvironmentViewDesktopPreview(StrEnum):
    CONNECTION_UNSUPPORTED = "connection_unsupported"
    NOT_CONFIGURED = "not_configured"
    SUPPORTED = "supported"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "EnvironmentViewDesktopPreview | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
