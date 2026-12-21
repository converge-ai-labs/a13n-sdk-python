from enum import StrEnum


class PricingConstraintKind(StrEnum):
    ALWAYS = "always"
    DAILY_TIME = "daily_time"
    START_DATE = "start_date"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "PricingConstraintKind | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
