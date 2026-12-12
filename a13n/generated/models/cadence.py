from enum import IntEnum


class Cadence(IntEnum):
    VALUE_3600 = 3600
    VALUE_21600 = 21600
    VALUE_86400 = 86400
    VALUE_604800 = 604800

    def __str__(self) -> str:
        return str(self.value)
