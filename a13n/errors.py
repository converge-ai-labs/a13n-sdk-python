"""Errors raised by the client, distinct from a Run's reported status."""

from typing import TYPE_CHECKING, Any, TypedDict

if TYPE_CHECKING:
    from .types import InboxEntry, Run


class A13nError(Exception):
    """Base class for SDK errors."""


class APIError(A13nError):
    """A Service request failed."""


class APIConnectionError(APIError):
    """The Service connection failed."""


class APITimeoutError(APIConnectionError):
    """The request or its deadline timed out."""


class FieldIssue(TypedDict):
    field: str
    reason: str


class APIStatusError(APIError):
    def __init__(
        self,
        status_code: int,
        *,
        code: str,
        message: str,
        request_id: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.status_code = status_code
        self.code = code
        self.message = message
        self.request_id = request_id
        self.details = details if details is not None else {}
        self.reason = self.details.get("reason")
        summary = f"{status_code} {code}: {message}"
        if request_id:
            summary += f" (request_id={request_id})"
        if status_code == 412 and (etag := self.details.get("current_etag")) is not None:
            summary += f"; read the current resource before retrying (current_etag={etag})"
        super().__init__(summary)

    @property
    def field_issues(self) -> list[FieldIssue]:
        """Structured validation issues, in the order reported by Service."""
        fields = self.details.get("fields")
        if not isinstance(fields, list):
            return []
        return [
            {"field": field, "reason": reason}
            for issue in fields
            if isinstance(issue, dict)
            and isinstance(field := issue.get("field"), str)
            and isinstance(reason := issue.get("reason"), str)
        ]

    def __repr__(self) -> str:
        return f"{type(self).__name__}(status_code={self.status_code}, code={self.code!r})"


class BadRequestError(APIStatusError): ...


class AuthenticationError(APIStatusError): ...


class PermissionDeniedError(APIStatusError): ...


class NotFoundError(APIStatusError): ...


class ConflictError(APIStatusError): ...


class PreconditionFailedError(APIStatusError): ...


class UnprocessableEntityError(APIStatusError): ...


class PreconditionRequiredError(APIStatusError): ...


class RateLimitError(APIStatusError): ...


class InternalServerError(APIStatusError): ...


_STATUS_ERRORS = {
    400: BadRequestError,
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    412: PreconditionFailedError,
    422: UnprocessableEntityError,
    428: PreconditionRequiredError,
    429: RateLimitError,
}


def status_error(status_code: int, body: Any, request_id: str | None) -> APIStatusError:
    error = body.get("error") if isinstance(body, dict) else None
    error = error if isinstance(error, dict) else {}
    details = error.get("details")
    cls = _STATUS_ERRORS.get(status_code, InternalServerError if status_code >= 500 else APIStatusError)
    return cls(
        status_code,
        code=error.get("code", "http_error"),
        message=error.get("message", "Service did not return an error envelope"),
        request_id=request_id or error.get("request_id"),
        details=details if isinstance(details, dict) else None,
    )


class UnexpectedResponseError(APIError):
    def __init__(self, message: str, *, status_code: int | None = None, request_id: str | None = None) -> None:
        self.status_code = status_code
        self.request_id = request_id
        if request_id:
            message += f" (request_id={request_id})"
        super().__init__(message)


class UnknownOutcomeError(APIError):
    """A dispatched write could not be confirmed."""

    def __init__(self, *, idempotency_key: str | None, evidence: object | None = None) -> None:
        self.idempotency_key = idempotency_key
        self.evidence = evidence
        message = "The write outcome is unknown; check the resource before issuing a new write"
        if idempotency_key is not None:
            message += f"; retain idempotency_key={idempotency_key!r} for recovery"
        super().__init__(message)


class InboxEntryError(A13nError):
    def __init__(self, entry: "InboxEntry", run: "Run | None" = None) -> None:
        self.entry = entry
        self.run = run
        self.blocked_by_run_id = blocked = entry.blocked_by_run_id if isinstance(entry.blocked_by_run_id, str) else None
        if blocked:
            super().__init__(
                f"Inbox entry {entry.id} is blocked by Run {blocked}; resolve that Run before waiting again"
            )
        else:
            super().__init__(f"Inbox entry {entry.id} is {entry.status}; it was not consumed")
