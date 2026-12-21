from enum import StrEnum


class TraceBackendTypeType0(StrEnum):
    LANGFUSE = "langfuse"
    LOGFIRE = "logfire"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "TraceBackendTypeType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
