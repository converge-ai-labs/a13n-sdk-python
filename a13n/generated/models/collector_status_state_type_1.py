from enum import StrEnum


class CollectorStatusStateType1(StrEnum):
    CAPACITY = "capacity"
    FAILED = "failed"
    NOT_CONFIGURED = "not_configured"
    NOT_SELECTED = "not_selected"
    PENDING = "pending"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "CollectorStatusStateType1 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
