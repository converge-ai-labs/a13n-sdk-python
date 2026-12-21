from enum import StrEnum


class GetRunSectionType0(StrEnum):
    BROWSER_BINDING = "browser_binding"
    BROWSER_BINDINGS = "browser_bindings"
    ENVIRONMENT_MOUNTS = "environment_mounts"
    FAILURE = "failure"
    INPUT = "input"
    LABELS = "labels"
    MEMORY_MOUNTS = "memory_mounts"
    OPTIONS = "options"
    OUTPUT = "output"
    PENDING = "pending"
    RESUME = "resume"
    USAGE_AT_SEAL = "usage_at_seal"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "GetRunSectionType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
