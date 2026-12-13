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
        archived (bool | Omit):
        auth (ConnectionAuth | Omit):
        client_secret (None | str | Omit):
        config (ConnectorConfig | McpConfig | Omit):
        credential (BearerCredential | HeadersCredential | None | Omit):
        enabled (bool | Omit):
        name (str | Omit):
    """

    archived: bool | Omit = OMIT
    auth: ConnectionAuth | Omit = OMIT
    client_secret: str | Omit | None = OMIT
    config: ConnectorConfig | McpConfig | Omit = OMIT
    credential: BearerCredential | HeadersCredential | Omit | None = OMIT
    enabled: bool | Omit = OMIT
    name: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.bearer_credential import BearerCredential
        from ..models.headers_credential import HeadersCredential
        from ..models.mcp_config import McpConfig

        archived = self.archived

        auth: str | Omit = OMIT
        if not isinstance(self.auth, Omit):
            auth = self.auth.value

        client_secret: str | Omit | None
        if isinstance(self.client_secret, Omit):
            client_secret = OMIT
        else:
            client_secret = self.client_secret

        config: dict[str, Any] | Omit
        if isinstance(self.config, Omit):
            config = OMIT
        elif isinstance(self.config, McpConfig):
            config = self.config.to_dict()
        else:
            config = self.config.to_dict()

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, BearerCredential):
            credential = self.credential.to_dict()
        elif isinstance(self.credential, HeadersCredential):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        enabled = self.enabled

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if archived is not OMIT:
            field_dict["archived"] = archived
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
        archived = d.pop("archived", OMIT)

        _auth = d.pop("auth", OMIT)
        auth: ConnectionAuth | Omit
        if isinstance(_auth, Omit):
            auth = OMIT
        else:
            auth = ConnectionAuth(_auth)

        def _parse_client_secret(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        client_secret = _parse_client_secret(d.pop("client_secret", OMIT))

        def _parse_config(data: object) -> ConnectorConfig | McpConfig | Omit:
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "268d4ed80a78")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_connection_config_type_0 = McpConfig.from_dict(data)

                return componentsschemas_connection_config_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_connection_config_type_1 = ConnectorConfig.from_dict(data)

                return componentsschemas_connection_config_type_1
            raise ValueError("Value does not match its Service union branch")

        config = _parse_config(d.pop("config", OMIT))

        def _parse_credential(data: object) -> BearerCredential | HeadersCredential | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "b000f7123cd4")
            if branch == 0:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_entered_credential_type_0 = BearerCredential.from_dict(data)

                return componentsschemas_entered_credential_type_0
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_entered_credential_type_1 = HeadersCredential.from_dict(data)

                return componentsschemas_entered_credential_type_1
            raise ValueError("Value does not match its Service union branch")

        credential = _parse_credential(d.pop("credential", OMIT))

        enabled = d.pop("enabled", OMIT)

        name = d.pop("name", OMIT)

        connection_update = cls(
            archived=archived,
            auth=auth,
            client_secret=client_secret,
            config=config,
            credential=credential,
            enabled=enabled,
            name=name,
        )

        return connection_update
