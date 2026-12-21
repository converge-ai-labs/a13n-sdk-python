from enum import StrEnum


class ItemPageView(StrEnum):
    COMPACT = "compact"
    DETAILED = "detailed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ItemPageView | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
