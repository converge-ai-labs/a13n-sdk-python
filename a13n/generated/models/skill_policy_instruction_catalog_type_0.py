from enum import StrEnum


class SkillPolicyInstructionCatalogType0(StrEnum):
    ALL = "all"
    NONE = "none"
    UNTRIGGERED = "untriggered"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "SkillPolicyInstructionCatalogType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
