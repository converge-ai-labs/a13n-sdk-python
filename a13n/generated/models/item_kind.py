from enum import StrEnum


class ItemKind(StrEnum):
    OBSERVATION = "observation"
    REASONING_MESSAGE = "reasoning_message"
    TEXT_MESSAGE = "text_message"
    TOOL_CALL = "tool_call"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ItemKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
