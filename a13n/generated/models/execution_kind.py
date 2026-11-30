from enum import StrEnum


class ExecutionKind(StrEnum):
    EXTERNAL = "external"
    MCP_TASK = "mcp_task"
    SHELL = "shell"

    def __str__(self) -> str:
        return str(self.value)
