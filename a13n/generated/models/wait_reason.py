from enum import StrEnum


class WaitReason(StrEnum):
    APPROVAL = "approval"
    CALL = "call"
    DESKTOP_CONTROL = "desktop_control"
    MULTIPLE = "multiple"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "WaitReason | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
