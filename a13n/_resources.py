"""Resource bindings, parsed HTTP evidence and cursor pagination."""

from collections.abc import AsyncIterator, Awaitable, Callable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    from .client import Client


@dataclass(frozen=True, repr=False)
class RawResponse[T]:
    """HTTP evidence alongside the parsed Service result."""

    status_code: int
    headers: Mapping[str, str]
    parsed: T
    content: bytes

    @property
    def etag(self) -> str | None:
        return self.headers.get("etag")

    @property
    def request_id(self) -> str | None:
        return self.headers.get("x-request-id")


class Resource:
    def __init__(self, client: "Client", bindings: Mapping[str, Any] | None = None) -> None:
        self._client = client
        self._bindings = dict(bindings or {})

    def _bind(self, name: str, value: str | int) -> dict[str, Any]:
        if value in ("", ".", ".."):
            raise ValueError("Resource selectors cannot be empty or dot segments")
        return {**self._bindings, name: value}


class CursorPage[Page, Item]:
    """Await the requested page, or iterate its items and subsequent pages."""

    def __init__(self, fetch: Callable[[Any], Awaitable[Page]], cursor: Any) -> None:
        self._fetch = fetch
        self._cursor = cursor

    def __await__(self):
        return self._fetch(self._cursor).__await__()

    async def __aiter__(self) -> AsyncIterator[Item]:
        from .errors import UnexpectedResponseError

        cursor = self._cursor
        seen = {cursor} if isinstance(cursor, str) else set()
        while True:
            page = await self._fetch(cursor)
            items = getattr(page, "items", None)
            if items is None:
                raise TypeError("The selected view is not an item collection; await the page directly")
            for item in items:
                yield cast("Item", item)
            cursor = getattr(page, "next_cursor", None)
            if not isinstance(cursor, str):
                return
            if cursor in seen:
                raise UnexpectedResponseError("Service repeated a pagination cursor")
            seen.add(cursor)
