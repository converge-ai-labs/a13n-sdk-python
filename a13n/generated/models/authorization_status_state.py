from enum import StrEnum


class AuthorizationStatusState(StrEnum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    REAUTHENTICATION_REQUIRED = "reauthentication_required"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "AuthorizationStatusState | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
