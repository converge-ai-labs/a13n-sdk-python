from enum import StrEnum


class MemoryRevisionDetailOp(StrEnum):
    CREATE = "create"
    DELETE = "delete"
    MOVE_IN = "move_in"
    MOVE_OUT = "move_out"
    UPDATE = "update"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "MemoryRevisionDetailOp | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
