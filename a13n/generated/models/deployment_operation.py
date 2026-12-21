from enum import StrEnum


class DeploymentOperation(StrEnum):
    DEPLOY = "deploy"
    RETIRE = "retire"
    UPGRADE = "upgrade"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "DeploymentOperation | None":
        if not isinstance(value, str) or not value:
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
