"""Service data models. Individual classes load on demand."""

from typing import TYPE_CHECKING

from .generated import models

if TYPE_CHECKING:
    from .generated.models import *  # noqa: F403
    from .generated.types import File as File

__all__ = ["File"]
__all__.extend(models.__all__)


def __getattr__(name: str):
    if name == "File":
        from .generated.types import File

        return File
    return getattr(models, name)


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
