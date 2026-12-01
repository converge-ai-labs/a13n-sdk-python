"""Service data models. Individual classes load on demand."""

from importlib import import_module
from typing import TYPE_CHECKING

from .generated import models

if TYPE_CHECKING:
    from ._citations import Citation as Citation
    from ._citations import CitationAnchor as CitationAnchor
    from ._citations import DocumentCitationSource as DocumentCitationSource
    from ._citations import WebCitationSource as WebCitationSource
    from .generated.models import *  # noqa: F403
    from .generated.types import File as File

__all__ = ["Citation", "CitationAnchor", "DocumentCitationSource", "File", "WebCitationSource"]
__all__.extend(models.__all__)


def __getattr__(name: str):
    if name == "File":
        from .generated.types import File

        return File
    if name in {"Citation", "CitationAnchor", "DocumentCitationSource", "WebCitationSource"}:
        return getattr(import_module("._citations", __package__), name)
    return getattr(models, name)


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
