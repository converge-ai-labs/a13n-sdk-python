from enum import StrEnum


class ToolDefinitionSupportedPermissionsItem(StrEnum):
    ALLOW = "allow"
    ASK = "ask"
    DENY = "deny"
    INHERIT = "inherit"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ToolDefinitionSupportedPermissionsItem | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
