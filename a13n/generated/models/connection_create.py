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


T = TypeVar("T", bound="ConnectionCreate")


@_attrs_define(repr=False)
class ConnectionCreate:
    """
    Attributes:
        config (ConnectorConfig | McpConfig):
        name (str):
        type_ (str):
        auth (ConnectionAuth | Omit):
        client_secret (None | str | Omit):
        connector_provider_id (None | str | Omit):
        credential (BearerCredential | HeadersCredential | None | Omit):
    """

    config: ConnectorConfig | McpConfig
    name: str
    type_: str
    auth: ConnectionAuth | Omit = OMIT
    client_secret: str | Omit | None = OMIT
    connector_provider_id: str | Omit | None = OMIT
    credential: BearerCredential | HeadersCredential | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.bearer_credential import BearerCredential
        from ..models.headers_credential import HeadersCredential
        from ..models.mcp_config import McpConfig

        config: dict[str, Any]
        if isinstance(self.config, McpConfig):
            config = self.config.to_dict()
        else:
            config = self.config.to_dict()

        name = self.name

        type_ = self.type_

        auth: str | Omit = OMIT
        if not isinstance(self.auth, Omit):
            auth = self.auth.value

        client_secret: str | Omit | None
        if isinstance(self.client_secret, Omit):
            client_secret = OMIT
        else:
            client_secret = self.client_secret

        connector_provider_id: str | Omit | None
        if isinstance(self.connector_provider_id, Omit):
            connector_provider_id = OMIT
        else:
            connector_provider_id = self.connector_provider_id

        credential: dict[str, Any] | Omit | None
        if isinstance(self.credential, Omit):
            credential = OMIT
        elif isinstance(self.credential, BearerCredential):
            credential = self.credential.to_dict()
        elif isinstance(self.credential, HeadersCredential):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "config": config,
                "name": name,
                "type": type_,
            }
        )
        if auth is not OMIT:
            field_dict["auth"] = auth
        if client_secret is not OMIT:
            field_dict["client_secret"] = client_secret
        if connector_provider_id is not OMIT:
            field_dict["connector_provider_id"] = connector_provider_id
        if credential is not OMIT:
            field_dict["credential"] = credential

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bearer_credential import BearerCredential
        from ..models.connector_config import ConnectorConfig
        from ..models.headers_credential import HeadersCredential
        from ..models.mcp_config import McpConfig

        d = dict(src_dict)

        def _parse_config(data: object) -> ConnectorConfig | McpConfig:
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

        config = _parse_config(d.pop("config"))

        name = d.pop("name")

        type_ = d.pop("type")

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

        def _parse_connector_provider_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        connector_provider_id = _parse_connector_provider_id(d.pop("connector_provider_id", OMIT))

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

        connection_create = cls(
            config=config,
            name=name,
            type_=type_,
            auth=auth,
            client_secret=client_secret,
            connector_provider_id=connector_provider_id,
            credential=credential,
        )

        return connection_create
