"""Async Python SDK for a13n Service."""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import types as types
    from . import webhooks as webhooks
    from ._resources import CursorPage as CursorPage
    from ._resources import RawResponse as RawResponse
    from .client import Client as Client
    from .client import HTTPEvent as HTTPEvent
    from .display import apply_item_patch as apply_item_patch
    from .errors import (
        A13nError as A13nError,
    )
    from .errors import (
        APIConnectionError as APIConnectionError,
    )
    from .errors import (
        APIError as APIError,
    )
    from .errors import (
        APIStatusError as APIStatusError,
    )
    from .errors import (
        APITimeoutError as APITimeoutError,
    )
    from .errors import (
        AuthenticationError as AuthenticationError,
    )
    from .errors import (
        BadRequestError as BadRequestError,
    )
    from .errors import (
        ConflictError as ConflictError,
    )
    from .errors import (
        FieldIssue as FieldIssue,
    )
    from .errors import (
        InboxEntryError as InboxEntryError,
    )
    from .errors import (
        InternalServerError as InternalServerError,
    )
    from .errors import (
        NotFoundError as NotFoundError,
    )
    from .errors import (
        PermissionDeniedError as PermissionDeniedError,
    )
    from .errors import (
        PreconditionFailedError as PreconditionFailedError,
    )
    from .errors import (
        PreconditionRequiredError as PreconditionRequiredError,
    )
    from .errors import (
        RateLimitError as RateLimitError,
    )
    from .errors import (
        UnexpectedResponseError as UnexpectedResponseError,
    )
    from .errors import (
        UnknownOutcomeError as UnknownOutcomeError,
    )
    from .errors import (
        UnprocessableEntityError as UnprocessableEntityError,
    )
    from .types import Approve as Approve
    from .types import Deny as Deny
    from .types import Failed as Failed
    from .types import Returned as Returned

__all__ = [
    "A13nError",
    "APIConnectionError",
    "APIError",
    "APIStatusError",
    "APITimeoutError",
    "Approve",
    "AuthenticationError",
    "BadRequestError",
    "Client",
    "ConflictError",
    "CursorPage",
    "Deny",
    "Failed",
    "FieldIssue",
    "HTTPEvent",
    "InboxEntryError",
    "InternalServerError",
    "NotFoundError",
    "PermissionDeniedError",
    "PreconditionFailedError",
    "PreconditionRequiredError",
    "RateLimitError",
    "RawResponse",
    "Returned",
    "UnexpectedResponseError",
    "UnknownOutcomeError",
    "UnprocessableEntityError",
    "apply_item_patch",
    "types",
    "webhooks",
]

_MODULES = {
    "Client": "client",
    "apply_item_patch": "display",
    "HTTPEvent": "client",
    "RawResponse": "_resources",
    "CursorPage": "_resources",
    "Approve": "types",
    "Deny": "types",
    "Failed": "types",
    "Returned": "types",
}


def __getattr__(name: str):
    if name == "__version__":
        from importlib.metadata import PackageNotFoundError, version

        try:
            value = version("a13n")
        except PackageNotFoundError:
            value = "0.0.0"
    elif name in {"types", "webhooks"}:
        value = import_module(f".{name}", __name__)
    elif name in __all__:
        value = getattr(import_module(f".{_MODULES.get(name, 'errors')}", __name__), name)
    else:
        raise AttributeError(name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*__all__, "__version__"})
