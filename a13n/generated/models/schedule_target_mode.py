from enum import StrEnum


class ScheduleTargetMode(StrEnum):
    NEW_THREAD = "new_thread"
    THREAD = "thread"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ScheduleTargetMode | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
