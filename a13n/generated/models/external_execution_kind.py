from enum import StrEnum


class ExternalExecutionKind(StrEnum):
    ASK_USER_QUESTION = "ask_user_question"
    CLIENT_TOOL = "client_tool"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ExternalExecutionKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
