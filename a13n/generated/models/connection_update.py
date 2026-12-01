from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.connection_auth import ConnectionAuth
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.bearer_credential import BearerCredential
    from ..models.connector_config import ConnectorConfig
    from ..models.headers_credential import HeadersCredential
    from ..models.mcp_config import McpConfig


T = TypeVar("T", bound="ConnectionUpdate")


@_attrs_define(repr=False)
class ConnectionUpdate:
    """
    Attributes:
        auth (ConnectionAuth | None | Omit):
        client_secret (None | str | Omit):
        config (ConnectorConfig | McpConfig | None | Omit):
        credential (BearerCredential | HeadersCredential | None | Omit):
        enabled (bool | None | Omit):
        name (None | str | Omit):
    """

    auth: ConnectionAuth | Omit | None = OMIT
    client_secret: str | Omit | None = OMIT
    config: ConnectorConfig | McpConfig | Omit | None = OMIT
    credential: BearerCredential | HeadersCredential | Omit | None = OMIT
    enabled: bool | Omit | None = OMIT
    name: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.bearer_credential import BearerCredential
        from ..models.connector_config import ConnectorConfig
        from ..models.headers_credential import HeadersCredential
        from ..models.mcp_config import McpConfig

        auth: str | Omit | None
        if isinstance(self.auth, Omit):
            auth = OMIT
        elif isinstance(self.auth, ConnectionAuth):
            auth = self.auth.value
        else:
            auth = self.auth

        client_secret: str | Omit | None
        if isinstance(self.client_secret, Omit):
            client_secret = OMIT
        else:
            client_secret = self.client_secret

        config: dict[str, Any] | Omit | None
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, McpConfig):
            config = self.config.to_dict()
        elif isinstance(self.config, ConnectorConfig):
            config = self.config.to_dict()
        else:
            config = self.config

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, BearerCredential):
            credential = self.credential.to_dict()
        elif isinstance(self.credential, HeadersCredential):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if auth is not OMIT:
            field_dict["auth"] = auth
        if client_secret is not OMIT:
            field_dict["client_secret"] = client_secret
        if config is not OMIT:
            field_dict["config"] = config
        if credential is not OMIT:
            field_dict["credential"] = credential
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if name is not OMIT:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bearer_credential import BearerCredential
        from ..models.connector_config import ConnectorConfig
        from ..models.headers_credential import HeadersCredential
        from ..models.mcp_config import McpConfig

        d = dict(src_dict)

        def _parse_auth(data: object) -> ConnectionAuth | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auth_type_0 = ConnectionAuth(data)

                return auth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionAuth | Omit | None, data)

        auth = _parse_auth(d.pop("auth", OMIT))

        def _parse_client_secret(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        client_secret = _parse_client_secret(d.pop("client_secret", OMIT))

        def _parse_config(data: object) -> ConnectorConfig | McpConfig | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_connection_config_type_0 = McpConfig.from_dict(data)

                return componentsschemas_connection_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_connection_config_type_1 = ConnectorConfig.from_dict(data)

                return componentsschemas_connection_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectorConfig | McpConfig | Omit | None, data)

        config = _parse_config(d.pop("config", OMIT))

        def _parse_credential(data: object) -> BearerCredential | HeadersCredential | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_entered_credential_type_0 = BearerCredential.from_dict(data)

                return componentsschemas_entered_credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_entered_credential_type_1 = HeadersCredential.from_dict(data)

                return componentsschemas_entered_credential_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BearerCredential | HeadersCredential | Omit | None, data)

        credential = _parse_credential(d.pop("credential", OMIT))

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        connection_update = cls(
            auth=auth,
            client_secret=client_secret,
            config=config,
            credential=credential,
            enabled=enabled,
            name=name,
        )

        return connection_update
