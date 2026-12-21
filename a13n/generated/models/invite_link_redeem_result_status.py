from enum import StrEnum


class InviteLinkRedeemResultStatus(StrEnum):
    ALREADY_MEMBER = "already_member"
    JOINED = "joined"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "InviteLinkRedeemResultStatus | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
