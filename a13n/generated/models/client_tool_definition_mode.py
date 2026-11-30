from enum import StrEnum


class ClientToolDefinitionMode(StrEnum):
    ASYNC = "async"
    BLOCKING = "blocking"

    def __str__(self) -> str:
        return str(self.value)
