from enum import StrEnum


class ExecutionKind(StrEnum):
    EXTERNAL = "external"
    MCP_TASK = "mcp_task"
    SHELL = "shell"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ExecutionKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
