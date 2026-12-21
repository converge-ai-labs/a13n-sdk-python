from enum import StrEnum


class Verb(StrEnum):
    ADMIN = "admin"
    READ = "read"
    RUN = "run"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Verb | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
