from enum import StrEnum


class ReadRunItemContentField(StrEnum):
    ALL = "all"
    ARGUMENTS = "arguments"
    FAILURE = "failure"
    METADATA = "metadata"
    RESULT = "result"
    RESULT_PARTS = "result_parts"
    TEXT = "text"
    VALUE = "value"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ReadRunItemContentField | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
