from enum import StrEnum


class QueryDataResulttype(StrEnum):
    MATRIX = "matrix"
    SCALAR = "scalar"
    STRING = "string"
    VECTOR = "vector"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "QueryDataResulttype | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
