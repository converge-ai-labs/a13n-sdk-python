from enum import StrEnum


class CollectorCapabilityReasonType0(StrEnum):
    MONITORING_DISABLED = "monitoring_disabled"
    NOT_CONFIGURED = "not_configured"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "CollectorCapabilityReasonType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
