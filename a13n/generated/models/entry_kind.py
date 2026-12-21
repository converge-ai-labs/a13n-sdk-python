from enum import StrEnum


class EntryKind(StrEnum):
    BROWSER_HANDBACK = "browser_handback"
    CHILD_MESSAGE = "child_message"
    CHILD_RESULT = "child_result"
    DESKTOP_HANDBACK = "desktop_handback"
    MESSAGE = "message"
    TOOL_RESULT = "tool_result"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "EntryKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
