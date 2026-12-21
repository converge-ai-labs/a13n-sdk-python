from enum import StrEnum


class DiagnosticsEnvd(StrEnum):
    NOT_VERIFIED = "not_verified"
    PREVIOUSLY_READY = "previously_ready"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "DiagnosticsEnvd | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
