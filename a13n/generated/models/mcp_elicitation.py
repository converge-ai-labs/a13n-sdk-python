from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mcp_elicitation_mode import McpElicitationMode
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.mcp_elicitation_schema_type_0 import McpElicitationSchemaType0


T = TypeVar("T", bound="McpElicitation")


@_attrs_define(repr=False)
class McpElicitation:
    """
    Attributes:
        expires_at (datetime.datetime):
        message (str):
        mode (McpElicitationMode):
        request_id (str):
        server_id (str):
        thread_id (str):
        kind (Literal['mcp_elicitation'] | Omit):
        run_id (None | str | Omit):
        schema (McpElicitationSchemaType0 | None | Omit):
        server_name (None | str | Omit):
        tool_call_id (None | str | Omit):
        url (None | str | Omit):
        url_host (None | str | Omit):
    """

    expires_at: datetime.datetime
    message: str
    mode: McpElicitationMode
    request_id: str
    server_id: str
    thread_id: str
    kind: Literal["mcp_elicitation"] | Omit = OMIT
    run_id: str | Omit | None = OMIT
    schema: McpElicitationSchemaType0 | Omit | None = OMIT
    server_name: str | Omit | None = OMIT
    tool_call_id: str | Omit | None = OMIT
    url: str | Omit | None = OMIT
    url_host: str | Omit | None = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mcp_elicitation_schema_type_0 import McpElicitationSchemaType0

        expires_at = self.expires_at.isoformat()

        message = self.message

        mode = self.mode.value

        request_id = self.request_id

        server_id = self.server_id

        thread_id = self.thread_id

        kind = self.kind

        run_id: str | Omit | None
        if isinstance(self.run_id, Omit):
            run_id = OMIT
        else:
            run_id = self.run_id

        schema: dict[str, Any] | Omit | None
        if isinstance(self.schema, Omit):
            schema = OMIT
        elif isinstance(self.schema, McpElicitationSchemaType0):
            schema = self.schema.to_dict()
        else:
            schema = self.schema

        server_name: str | Omit | None
        if isinstance(self.server_name, Omit):
            server_name = OMIT
        else:
            server_name = self.server_name

        tool_call_id: str | Omit | None
        if isinstance(self.tool_call_id, Omit):
            tool_call_id = OMIT
        else:
            tool_call_id = self.tool_call_id

        url: str | Omit | None
        if isinstance(self.url, Omit):
            url = OMIT
        else:
            url = self.url

        url_host: str | Omit | None
        if isinstance(self.url_host, Omit):
            url_host = OMIT
        else:
            url_host = self.url_host

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "message": message,
                "mode": mode,
                "request_id": request_id,
                "server_id": server_id,
                "thread_id": thread_id,
            }
        )
        if kind is not OMIT:
            field_dict["kind"] = kind
        if run_id is not OMIT:
            field_dict["run_id"] = run_id
        if schema is not OMIT:
            field_dict["schema"] = schema
        if server_name is not OMIT:
            field_dict["server_name"] = server_name
        if tool_call_id is not OMIT:
            field_dict["tool_call_id"] = tool_call_id
        if url is not OMIT:
            field_dict["url"] = url
        if url_host is not OMIT:
            field_dict["url_host"] = url_host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_elicitation_schema_type_0 import McpElicitationSchemaType0

        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        message = d.pop("message")

        mode = McpElicitationMode(d.pop("mode"))

        request_id = d.pop("request_id")

        server_id = d.pop("server_id")

        thread_id = d.pop("thread_id")

        kind = cast(Literal["mcp_elicitation"] | Omit, d.pop("kind", OMIT))
        if kind != "mcp_elicitation" and not isinstance(kind, Omit):
            raise ValueError(f"kind must match const 'mcp_elicitation', got '{kind}'")

        def _parse_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        run_id = _parse_run_id(d.pop("run_id", OMIT))

        def _parse_schema(data: object) -> McpElicitationSchemaType0 | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_0 = McpElicitationSchemaType0.from_dict(data)

                return schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(McpElicitationSchemaType0 | Omit | None, data)

        schema = _parse_schema(d.pop("schema", OMIT))

        def _parse_server_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        server_name = _parse_server_name(d.pop("server_name", OMIT))

        def _parse_tool_call_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        tool_call_id = _parse_tool_call_id(d.pop("tool_call_id", OMIT))

        def _parse_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        url = _parse_url(d.pop("url", OMIT))

        def _parse_url_host(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        url_host = _parse_url_host(d.pop("url_host", OMIT))

        mcp_elicitation = cls(
            expires_at=expires_at,
            message=message,
            mode=mode,
            request_id=request_id,
            server_id=server_id,
            thread_id=thread_id,
            kind=kind,
            run_id=run_id,
            schema=schema,
            server_name=server_name,
            tool_call_id=tool_call_id,
            url=url,
            url_host=url_host,
        )

        mcp_elicitation.additional_properties = d
        return mcp_elicitation

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
