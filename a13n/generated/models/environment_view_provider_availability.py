from enum import StrEnum


class EnvironmentViewProviderAvailability(StrEnum):
    APP_DISABLED = "app_disabled"
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "EnvironmentViewProviderAvailability | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
