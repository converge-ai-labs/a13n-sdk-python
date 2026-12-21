from enum import StrEnum


class DispatchOutcome(StrEnum):
    ADMISSION_FAILED = "admission_failed"
    ADMITTED = "admitted"
    AUTHORITY_INVALID = "authority_invalid"
    NO_NEW_RUNS = "no_new_runs"
    TRACE_UNAVAILABLE = "trace_unavailable"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "DispatchOutcome | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
