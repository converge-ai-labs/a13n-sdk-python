from enum import StrEnum


class SystemPreset(StrEnum):
    GENERAL = "general"
    JOURNAL = "journal"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "SystemPreset | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
