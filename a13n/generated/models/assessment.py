from enum import StrEnum


class Assessment(StrEnum):
    CONFIRMED = "confirmed"
    EXPECTED = "expected"
    FALSE_POSITIVE = "false_positive"
    INSUFFICIENT = "insufficient"
    UNREVIEWED = "unreviewed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Assessment | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
