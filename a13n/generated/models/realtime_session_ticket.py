from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.ice_server import IceServer


T = TypeVar("T", bound="RealtimeSessionTicket")


@_attrs_define(repr=False)
class RealtimeSessionTicket:
    """
    Attributes:
        audio_input_hz (int):
        audio_output_hz (int):
        expires_in (int): Ticket lifetime in seconds.
        max_duration_seconds (int):
        run_id (str):
        session_id (str):
        subprotocol (Literal['a13n.realtime.v1']): Offer this protocol first and the ticket second.
        thread_id (str):
        ticket (str): Single-use connection credential. Pass it as the second WebSocket subprotocol.
        websocket_path (str): WebSocket path relative to the Service origin.
        ice_servers (list[IceServer] | Omit):
        maturity (Literal['alpha'] | Omit):
    """

    audio_input_hz: int
    audio_output_hz: int
    expires_in: int
    max_duration_seconds: int
    run_id: str
    session_id: str
    subprotocol: Literal["a13n.realtime.v1"]
    thread_id: str
    ticket: str
    websocket_path: str
    ice_servers: list[IceServer] | Omit = OMIT
    maturity: Literal["alpha"] | Omit = OMIT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_input_hz = self.audio_input_hz

        audio_output_hz = self.audio_output_hz

        expires_in = self.expires_in

        max_duration_seconds = self.max_duration_seconds

        run_id = self.run_id

        session_id = self.session_id

        subprotocol = self.subprotocol

        thread_id = self.thread_id

        ticket = self.ticket

        websocket_path = self.websocket_path

        ice_servers: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.ice_servers, Omit):
            ice_servers = []
            for ice_servers_item_data in self.ice_servers:
                ice_servers_item = ice_servers_item_data.to_dict()
                ice_servers.append(ice_servers_item)

        maturity = self.maturity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audio_input_hz": audio_input_hz,
                "audio_output_hz": audio_output_hz,
                "expires_in": expires_in,
                "max_duration_seconds": max_duration_seconds,
                "run_id": run_id,
                "session_id": session_id,
                "subprotocol": subprotocol,
                "thread_id": thread_id,
                "ticket": ticket,
                "websocket_path": websocket_path,
            }
        )
        if ice_servers is not OMIT:
            field_dict["ice_servers"] = ice_servers
        if maturity is not OMIT:
            field_dict["maturity"] = maturity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ice_server import IceServer

        d = dict(src_dict)
        audio_input_hz = d.pop("audio_input_hz")

        audio_output_hz = d.pop("audio_output_hz")

        expires_in = d.pop("expires_in")

        max_duration_seconds = d.pop("max_duration_seconds")

        run_id = d.pop("run_id")

        session_id = d.pop("session_id")

        subprotocol = d.pop("subprotocol")
        if subprotocol != "a13n.realtime.v1" or type(subprotocol) is not str:
            raise ValueError("subprotocol does not match its Service const")
        subprotocol = cast(Literal["a13n.realtime.v1"], subprotocol)

        thread_id = d.pop("thread_id")

        ticket = d.pop("ticket")

        websocket_path = d.pop("websocket_path")

        _ice_servers = d.pop("ice_servers", OMIT)
        ice_servers: list[IceServer] | Omit = OMIT
        if _ice_servers is not OMIT:
            ice_servers = []
            for ice_servers_item_data in _ice_servers:
                ice_servers_item = IceServer.from_dict(ice_servers_item_data)

                ice_servers.append(ice_servers_item)

        maturity = d.pop("maturity", OMIT)
        if not isinstance(maturity, Omit) and (maturity != "alpha" or type(maturity) is not str):
            raise ValueError("maturity does not match its Service const")
        maturity = cast(Literal["alpha"] | Omit, maturity)

        realtime_session_ticket = cls(
            audio_input_hz=audio_input_hz,
            audio_output_hz=audio_output_hz,
            expires_in=expires_in,
            max_duration_seconds=max_duration_seconds,
            run_id=run_id,
            session_id=session_id,
            subprotocol=subprotocol,
            thread_id=thread_id,
            ticket=ticket,
            websocket_path=websocket_path,
            ice_servers=ice_servers,
            maturity=maturity,
        )

        realtime_session_ticket.additional_properties = d
        return realtime_session_ticket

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
