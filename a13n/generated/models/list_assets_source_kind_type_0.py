from enum import StrEnum


class ListAssetsSourceKindType0(StrEnum):
    AGENT_RUN = "agent_run"
    USER_UPLOAD = "user_upload"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ListAssetsSourceKindType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
