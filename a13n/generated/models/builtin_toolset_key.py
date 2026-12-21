from enum import StrEnum


class BuiltinToolsetKey(StrEnum):
    ASSETS = "assets"
    BROWSER = "browser"
    COMPUTER = "computer"
    FILES = "files"
    MEMORY = "memory"
    OBJECT_STORE = "object_store"
    SHELL = "shell"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "BuiltinToolsetKey | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
