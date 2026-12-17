from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.mcp_config_authority import McpConfigAuthority
from ..models.startup_error_policy import StartupErrorPolicy
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.mcp_config_object_ref_tools import McpConfigObjectRefTools
    from ..models.o_auth_settings import OAuthSettings


T = TypeVar("T", bound="McpConfig")


@_attrs_define(repr=False)
class McpConfig:
    """
    Attributes:
        url (str):
        authority (McpConfigAuthority | Omit):
        durable_tasks (bool | Omit):
        forward_context_headers (bool | Omit):
        headers (list[str] | Omit):
        oauth (None | OAuthSettings | Omit):
        object_ref_tools (McpConfigObjectRefTools | Omit): Object Reference Transport rules by original tool name; '*'
            matches any characters. Exact names win, then more literal characters, with false winning equally specific
            patterns. Use {'*': true} to enable all tools; unmatched tools retain native metadata, defaulting to false.
        on_error (StartupErrorPolicy | Omit):
        tool_prefix (bool | str | Omit):
        tools (list[str] | None | Omit):
    """

    url: str
    authority: McpConfigAuthority | Omit = OMIT
    durable_tasks: bool | Omit = OMIT
    forward_context_headers: bool | Omit = OMIT
    headers: list[str] | Omit = OMIT
    oauth: OAuthSettings | Omit | None = OMIT
    object_ref_tools: McpConfigObjectRefTools | Omit = OMIT
    on_error: StartupErrorPolicy | Omit = OMIT
    tool_prefix: bool | str | Omit = OMIT
    tools: list[str] | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.o_auth_settings import OAuthSettings

        url = self.url

        authority: str | Omit = OMIT
        if not isinstance(self.authority, Omit):
            authority = self.authority.value

        durable_tasks = self.durable_tasks

        forward_context_headers = self.forward_context_headers

        headers: list[str] | Omit = OMIT
        if not isinstance(self.headers, Omit):
            headers = self.headers

        oauth: dict[str, Any] | Omit | None
        if isinstance(self.oauth, Omit):
            oauth = OMIT
        elif isinstance(self.oauth, OAuthSettings):
            oauth = self.oauth.to_dict()
        else:
            oauth = self.oauth

        object_ref_tools: dict[str, Any] | Omit = OMIT
        if not isinstance(self.object_ref_tools, Omit):
            object_ref_tools = self.object_ref_tools.to_dict()

        on_error: str | Omit = OMIT
        if not isinstance(self.on_error, Omit):
            on_error = self.on_error.value

        tool_prefix: bool | str | Omit
        if isinstance(self.tool_prefix, Omit):
            tool_prefix = OMIT
        else:
            tool_prefix = self.tool_prefix

        tools: list[str] | Omit | None
        if isinstance(self.tools, Omit):
            tools = OMIT
        elif isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
            }
        )
        if authority is not OMIT:
            field_dict["authority"] = authority
        if durable_tasks is not OMIT:
            field_dict["durable_tasks"] = durable_tasks
        if forward_context_headers is not OMIT:
            field_dict["forward_context_headers"] = forward_context_headers
        if headers is not OMIT:
            field_dict["headers"] = headers
        if oauth is not OMIT:
            field_dict["oauth"] = oauth
        if object_ref_tools is not OMIT:
            field_dict["object_ref_tools"] = object_ref_tools
        if on_error is not OMIT:
            field_dict["on_error"] = on_error
        if tool_prefix is not OMIT:
            field_dict["tool_prefix"] = tool_prefix
        if tools is not OMIT:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_config_object_ref_tools import McpConfigObjectRefTools
        from ..models.o_auth_settings import OAuthSettings

        d = dict(src_dict)
        url = d.pop("url")

        _authority = d.pop("authority", OMIT)
        authority: McpConfigAuthority | Omit
        if isinstance(_authority, Omit):
            authority = OMIT
        else:
            authority = McpConfigAuthority(_authority)

        durable_tasks = d.pop("durable_tasks", OMIT)

        forward_context_headers = d.pop("forward_context_headers", OMIT)

        headers = cast(list[str], d.pop("headers", OMIT))

        def _parse_oauth(data: object) -> OAuthSettings | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            oauth_type_0 = OAuthSettings.from_dict(data)

            return oauth_type_0

        oauth = _parse_oauth(d.pop("oauth", OMIT))

        _object_ref_tools = d.pop("object_ref_tools", OMIT)
        object_ref_tools: McpConfigObjectRefTools | Omit
        if isinstance(_object_ref_tools, Omit):
            object_ref_tools = OMIT
        else:
            object_ref_tools = McpConfigObjectRefTools.from_dict(_object_ref_tools)

        _on_error = d.pop("on_error", OMIT)
        on_error: StartupErrorPolicy | Omit
        if isinstance(_on_error, Omit):
            on_error = OMIT
        else:
            on_error = StartupErrorPolicy(_on_error)

        def _parse_tool_prefix(data: object) -> bool | str | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "9dce35637b01")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                return cast(bool, data)
            raise ValueError("Value does not match its Service union branch")

        tool_prefix = _parse_tool_prefix(d.pop("tool_prefix", OMIT))

        def _parse_tools(data: object) -> list[str] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, list):
                raise ValueError("Value does not match its Service union branch")
            tools_type_0 = cast(list[str], data)

            return tools_type_0

        tools = _parse_tools(d.pop("tools", OMIT))

        mcp_config = cls(
            url=url,
            authority=authority,
            durable_tasks=durable_tasks,
            forward_context_headers=forward_context_headers,
            headers=headers,
            oauth=oauth,
            object_ref_tools=object_ref_tools,
            on_error=on_error,
            tool_prefix=tool_prefix,
            tools=tools,
        )

        return mcp_config
