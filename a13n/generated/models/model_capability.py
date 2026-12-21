from enum import StrEnum


class ModelCapability(StrEnum):
    AUDIO_UNDERSTANDING = "audio_understanding"
    DOCUMENT_UNDERSTANDING = "document_understanding"
    IMAGE_UNDERSTANDING = "image_understanding"
    VIDEO_UNDERSTANDING = "video_understanding"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ModelCapability | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
