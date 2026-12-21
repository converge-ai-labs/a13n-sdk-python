from enum import StrEnum


class EnvironmentViewKind(StrEnum):
    EXTERNAL = "external"
    EXTERNAL_HTTP = "external_http"
    MANAGED = "managed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "EnvironmentViewKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
