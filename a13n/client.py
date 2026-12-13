"""Async client, credential modes, and request policy."""

from __future__ import annotations

import asyncio
import inspect
import json
import logging
import os
import ssl
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from copy import copy
from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from io import BytesIO
from ipaddress import ip_address
from typing import Any, TypedDict, Unpack

import httpx

from ._resources import RawResponse
from .errors import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    UnexpectedResponseError,
    UnknownOutcomeError,
    status_error,
)
from .generated.http_metadata import DEVICE_CREDENTIAL_HEADER, RETRY_AFTER_HEADER
from .generated.resources import RawServiceResources, ServiceResources
from .generated.types import OMIT, Omit

_LOG = logging.getLogger("a13n")
_AMBIGUOUS = {408, 500, 502, 503, 504}
_RETRYABLE = _AMBIGUOUS | {429}
_MAX_RETRY_DELAY = 60
_MAX_ERROR_BODY_BYTES = 1024 * 1024
_UNSENT = (httpx.ConnectError, httpx.ConnectTimeout, httpx.PoolTimeout)


@dataclass(frozen=True)
class HTTPEvent:
    """Redacted metadata for a request or response hook."""

    method: str
    attempt: int
    status_code: int | None = None
    request_id: str | None = None


async def _emit(hook: Callable[[HTTPEvent], Any] | None, event: HTTPEvent) -> None:
    _LOG.debug("HTTP %s attempt=%d status=%s", event.method, event.attempt, event.status_code)
    if hook is not None:
        result = hook(event)
        if inspect.isawaitable(result):
            await result


def _retry_delay(attempt: int, header: str | None) -> float:
    if header is not None:
        try:
            delay = float(header)
        except ValueError:
            try:
                delay = max(0, (parsedate_to_datetime(header) - datetime.now(UTC)).total_seconds())
            except (ValueError, TypeError, OverflowError):
                delay = -1
        if delay >= 0:
            return delay
    return min(0.25 * (2**attempt), _MAX_RETRY_DELAY)


async def _read_error_body(response: httpx.Response) -> Any:
    try:
        length = response.headers.get("content-length")
        if length is not None and length.isascii() and length.isdecimal() and int(length) > _MAX_ERROR_BODY_BYTES:
            return None
        content = bytearray()
        async for chunk in response.aiter_bytes():
            if len(content) + len(chunk) > _MAX_ERROR_BODY_BYTES:
                return None
            content.extend(chunk)
        return json.loads(content)
    except (httpx.RequestError, ValueError, RecursionError):
        return None


async def _http_failure(response: httpx.Response) -> tuple[APIStatusError | UnexpectedResponseError, bool]:
    request_id = response.headers.get("x-request-id")
    if response.status_code < 400:
        return UnexpectedResponseError(
            f"Unexpected HTTP status {response.status_code}",
            status_code=response.status_code,
            request_id=request_id,
        ), False
    body = await _read_error_body(response)
    error = body.get("error") if isinstance(body, dict) else None
    service_envelope = (
        isinstance(error, dict)
        and all(isinstance(error.get(key), str) for key in ("code", "message", "request_id"))
        and isinstance(error.get("details"), dict)
    )
    return status_error(response.status_code, body, request_id, headers=response.headers), service_envelope


def _replayable(request: dict[str, Any]) -> bool:
    # HTTPX rewinds BytesIO multipart parts before writing. Other caller-owned
    # files or streaming bodies are single-use at this boundary.
    if request.get("content") is not None and not isinstance(request["content"], (str, bytes)):
        return False
    return all(isinstance(part[1], (bytes, str, BytesIO)) for _, part in request.get("files", ()))


@dataclass(repr=False)
class _Auth:
    api_key: str | None = None
    session: bool = False
    csrf: str | None = None


class _ClientOptions(TypedDict, total=False):
    timeout: float
    max_retries: int
    ca_bundle: str | None
    http_client: httpx.AsyncClient | None
    transport: httpx.AsyncBaseTransport | None
    on_request: Callable[[HTTPEvent], Any] | None
    on_response: Callable[[HTTPEvent], Any] | None


class Client(ServiceResources):
    """Async Service client. Use Client.public(url) for anonymous requests."""

    def __init__(
        self,
        service_url: str | None = None,
        api_key: str | None = None,
        *,
        timeout: float = 30,
        max_retries: int = 2,
        ca_bundle: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
        on_request: Callable[[HTTPEvent], Any] | None = None,
        on_response: Callable[[HTTPEvent], Any] | None = None,
    ) -> None:
        if service_url is None:
            service_url = os.getenv("A13N_SERVICE_URL")
            if api_key is None:
                api_key = os.getenv("A13N_API_KEY")
        if not service_url or not api_key:
            raise ValueError("Set A13N_SERVICE_URL and A13N_API_KEY, or pass service_url and api_key explicitly")
        self._setup(
            service_url,
            _Auth(api_key=api_key),
            timeout=timeout,
            max_retries=max_retries,
            ca_bundle=ca_bundle,
            http_client=http_client,
            transport=transport,
            on_request=on_request,
            on_response=on_response,
        )

    @classmethod
    def public(cls, service_url: str, **options: Unpack[_ClientOptions]) -> Client:
        client = cls.__new__(cls)
        client._setup(service_url, _Auth(), **options)
        return client

    @classmethod
    async def login_session(
        cls,
        service_url: str,
        *,
        email: str,
        password: str,
        **options: Unpack[_ClientOptions],
    ) -> Client:
        from .types import LoginInput

        client = cls.__new__(cls)
        client._setup(service_url, _Auth(session=True), **options)
        try:
            login = await client.auth.login(body=LoginInput(email=email, password=password))
            client._auth.csrf = login.csrf_token
        except BaseException:
            await client.aclose()
            raise
        return client

    def _setup(
        self,
        service_url: str,
        auth: _Auth,
        *,
        timeout: float = 30,
        max_retries: int = 2,
        ca_bundle: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
        on_request: Callable[[HTTPEvent], Any] | None = None,
        on_response: Callable[[HTTPEvent], Any] | None = None,
    ) -> None:
        url = httpx.URL(service_url)
        if url.scheme not in ("http", "https") or not url.host or url.userinfo or url.query or url.fragment:
            raise ValueError("service_url must be an HTTP(S) URL without credentials, query or fragment")
        if http_client is not None and (transport is not None or ca_bundle is not None):
            raise ValueError("Configure the transport and CA bundle on the injected http_client")
        if max_retries < 0:
            raise ValueError("max_retries must be nonnegative")
        self._base = url.copy_with(path=url.path.rstrip("/") + "/")
        self._origin = str(url.copy_with(path="")).rstrip("/")
        self._verify = ssl.create_default_context(cafile=ca_bundle) if ca_bundle else True
        self._http = (
            http_client
            if http_client is not None
            else httpx.AsyncClient(
                verify=self._verify,
                transport=transport,
                follow_redirects=False,
                trust_env=False,
            )
        )
        self._owns_http = http_client is None
        self._timeout = timeout
        self._max_retries = max_retries
        self._auth = auth
        self._workspace: str | None = None
        self._on_request = on_request
        self._on_response = on_response
        super().__init__(self)

    def with_options(self, *, workspace: str) -> Client:
        return self.with_workspace(workspace)

    def with_workspace(self, workspace: str) -> Client:
        """Bind a workspace on a login session, sharing HTTP transport and cookies."""
        if not self._auth.session:
            raise ValueError("workspace scoping requires a login session")
        scoped = copy(self)
        scoped._client = scoped
        scoped._workspace = workspace
        scoped._owns_http = False
        return scoped

    @property
    def with_raw_response(self) -> RawServiceResources:
        return RawServiceResources(self)

    def _build(
        self,
        request: dict[str, Any],
        workspace_scoped: bool,
        *,
        streaming: bool = False,
        device_credential: str | Omit = OMIT,
    ) -> httpx.Request:
        kwargs = dict(request)
        path = kwargs.pop("url")
        url = self._base.join(path.lstrip("/"))
        timeout = httpx.Timeout(self._timeout, read=None) if streaming else self._timeout
        built = self._http.build_request(url=url, timeout=timeout, **kwargs)
        # Credential mode is explicit even when a caller injects an HTTP client
        # that has default headers, cookies, auth or redirect handling.
        for name in ("authorization", "origin", "x-workspace-id", "x-csrf-token", DEVICE_CREDENTIAL_HEADER):
            built.headers.pop(name, None)
        if not isinstance(device_credential, Omit):
            if not isinstance(device_credential, str) or not device_credential:
                raise ValueError("A device credential is required")
            if built.url.scheme != "https" and built.url.host != "localhost":
                try:
                    loopback = ip_address(built.url.host).is_loopback
                except ValueError:
                    loopback = False
                if not loopback:
                    raise ValueError("A native device credential requires HTTPS or a loopback URL")
            built.headers.pop("cookie", None)
            built.headers[DEVICE_CREDENTIAL_HEADER] = f"Bearer {device_credential}"
            return built
        if not self._auth.session:
            built.headers.pop("cookie", None)
        if self._auth.api_key is not None:
            built.headers["Authorization"] = f"Bearer {self._auth.api_key}"
        if self._auth.session:
            built.headers["Origin"] = self._origin
            if workspace_scoped and self._workspace is not None:
                built.headers["X-Workspace-ID"] = self._workspace
            if self._auth.csrf is not None and built.method not in {"GET", "HEAD", "OPTIONS"}:
                built.headers["X-CSRF-Token"] = self._auth.csrf
        return built

    async def _request[T](
        self,
        request: dict[str, Any],
        parse: Callable[[httpx.Response], T],
        success: tuple[int, ...],
        workspace_scoped: bool,
        retry: str,
        *,
        device_credential: str | Omit = OMIT,
    ) -> RawResponse[T]:
        headers = httpx.Headers(request.get("headers"))
        method = request["method"].upper()
        write = method not in {"GET", "HEAD", "OPTIONS"}
        key = headers.get("idempotency-key")
        can_retry = retry in {"safe_read", "safe_repeat_post"} or (retry == "idempotent_keyed_post" and key)
        retries = self._max_retries if can_retry and "if-match" not in headers and _replayable(request) else 0
        possibly_sent = False
        ambiguous_response: APIStatusError | None = None
        response: httpx.Response | None = None
        in_flight = False
        now = asyncio.get_running_loop().time
        deadline = now() + self._timeout
        try:
            async with asyncio.timeout_at(deadline):
                for attempt in range(retries + 1):
                    built = self._build(request, workspace_scoped, device_credential=device_credential)
                    await _emit(self._on_request, HTTPEvent(method, attempt + 1))
                    try:
                        in_flight = True
                        response = await self._http.send(built, auth=None, stream=True, follow_redirects=False)
                        try:
                            if response.status_code in success:
                                await response.aread()
                                rejected = None
                            else:
                                rejected = await _http_failure(response)
                        finally:
                            await response.aclose()
                        in_flight = False
                    except httpx.TransportError as exc:
                        in_flight = False
                        if not isinstance(exc, _UNSENT):
                            possibly_sent = True
                        if attempt < retries and (delay := _retry_delay(attempt, None)) < deadline - now():
                            await asyncio.sleep(delay)
                            continue
                        if write and possibly_sent:
                            raise UnknownOutcomeError(idempotency_key=key, evidence=ambiguous_response) from exc
                        cls = APITimeoutError if isinstance(exc, httpx.TimeoutException) else APIConnectionError
                        raise cls("Service request failed; check the connection and timeout") from exc
                    request_id = response.headers.get("x-request-id")
                    await _emit(self._on_response, HTTPEvent(method, attempt + 1, response.status_code, request_id))
                    if rejected is not None:
                        failure, service_envelope = rejected
                        if write and response.status_code in _AMBIGUOUS and not service_envelope:
                            possibly_sent = True
                            assert isinstance(failure, APIStatusError)
                            ambiguous_response = failure
                        if response.status_code in _RETRYABLE and attempt < retries:
                            delay = _retry_delay(attempt, response.headers.get(RETRY_AFTER_HEADER))
                            if delay <= _MAX_RETRY_DELAY and delay < deadline - now():
                                await asyncio.sleep(delay)
                                continue
                        if write and possibly_sent:
                            raise UnknownOutcomeError(idempotency_key=key, evidence=ambiguous_response) from failure
                        raise failure
                    try:
                        parsed = parse(response)
                    except (ValueError, KeyError, TypeError, AttributeError):
                        evidence = UnexpectedResponseError(
                            "Malformed Service response",
                            status_code=response.status_code,
                            request_id=request_id,
                        )
                        if write:
                            raise UnknownOutcomeError(idempotency_key=key, evidence=evidence) from None
                        raise evidence from None
                    return RawResponse(response.status_code, response.headers, parsed, response.content)
        except TimeoutError as exc:
            if write and (in_flight or possibly_sent or response is not None):
                raise UnknownOutcomeError(idempotency_key=key, evidence=ambiguous_response or response) from exc
            raise APITimeoutError("Service request deadline expired") from exc
        raise AssertionError("Request attempts exhausted")

    @asynccontextmanager
    async def _stream(
        self,
        request: dict[str, Any],
        success: tuple[int, ...],
        workspace_scoped: bool,
        _retry: str = "none",
    ) -> AsyncIterator[httpx.Response]:
        built = self._build(request, workspace_scoped, streaming=True)
        await _emit(self._on_request, HTTPEvent(built.method, 1))
        try:
            # Establish headers under the HTTP deadline; ordinary reads on the
            # long-lived stream still have no read deadline.
            try:
                async with asyncio.timeout(self._timeout):
                    response = await self._http.send(built, auth=None, stream=True, follow_redirects=False)
            except TimeoutError as exc:
                raise APITimeoutError("Service stream did not establish before the deadline") from exc
            try:
                await _emit(
                    self._on_response,
                    HTTPEvent(
                        built.method,
                        1,
                        response.status_code,
                        response.headers.get("x-request-id"),
                    ),
                )
                if response.status_code not in success:
                    try:
                        async with asyncio.timeout(self._timeout):
                            failure, _ = await _http_failure(response)
                    except TimeoutError:
                        failure = status_error(
                            response.status_code, None, response.headers.get("x-request-id"), headers=response.headers
                        )
                    raise failure
                yield response
            finally:
                await response.aclose()
        except httpx.TimeoutException as exc:
            raise APITimeoutError("Service stream timed out") from exc
        except httpx.TransportError as exc:
            raise APIConnectionError("Service stream disconnected") from exc

    async def __aenter__(self) -> Client:
        return self

    async def __aexit__(self, *_args: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if self._owns_http:
            await self._http.aclose()
