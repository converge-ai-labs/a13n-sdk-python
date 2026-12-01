from enum import StrEnum


class ExternalExecutionKind(StrEnum):
    ASK_USER_QUESTION = "ask_user_question"
    CLIENT_TOOL = "client_tool"

    def __str__(self) -> str:
        return str(self.value)
