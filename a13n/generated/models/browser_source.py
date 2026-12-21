from enum import StrEnum


class BrowserSource(StrEnum):
    EXTERNAL_CDP = "external_cdp"
    MANAGED = "managed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "BrowserSource | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
