from enum import StrEnum


class GetTraceSectionType0(StrEnum):
    ATTRIBUTES = "attributes"
    EVENTS = "events"
    INPUT = "input"
    LINKS = "links"
    OUTPUT = "output"
    RESOURCE_ATTRIBUTES = "resource_attributes"
    USAGE = "usage"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "GetTraceSectionType0 | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
