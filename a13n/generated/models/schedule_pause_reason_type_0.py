from enum import StrEnum


class SchedulePauseReasonType0(StrEnum):
    AUTHORITY_INVALID = "authority_invalid"
    MANUAL = "manual"
    TARGET_INVALID = "target_invalid"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "SchedulePauseReasonType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
