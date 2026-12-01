from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="DaemonMetrics")


@_attrs_define(repr=False)
class DaemonMetrics:
    """
    Attributes:
        connections (int):
        sessions (int):
        processes (int | None | Omit):
        retained_output_bytes (int | None | Omit):
        transfers (int | None | Omit):
    """

    connections: int
    sessions: int
    processes: int | Omit | None = OMIT
    retained_output_bytes: int | Omit | None = OMIT
    transfers: int | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        connections = self.connections

        sessions = self.sessions

        processes: int | Omit | None
        if isinstance(self.processes, Omit):
            processes = OMIT
        else:
            processes = self.processes

        retained_output_bytes: int | Omit | None
        if isinstance(self.retained_output_bytes, Omit):
            retained_output_bytes = OMIT
        else:
            retained_output_bytes = self.retained_output_bytes

        transfers: int | Omit | None
        if isinstance(self.transfers, Omit):
            transfers = OMIT
        else:
            transfers = self.transfers

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connections": connections,
                "sessions": sessions,
            }
        )
        if processes is not OMIT:
            field_dict["processes"] = processes
        if retained_output_bytes is not OMIT:
            field_dict["retained_output_bytes"] = retained_output_bytes
        if transfers is not OMIT:
            field_dict["transfers"] = transfers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connections = d.pop("connections")

        sessions = d.pop("sessions")

        def _parse_processes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        processes = _parse_processes(d.pop("processes", OMIT))

        def _parse_retained_output_bytes(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        retained_output_bytes = _parse_retained_output_bytes(d.pop("retained_output_bytes", OMIT))

        def _parse_transfers(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        transfers = _parse_transfers(d.pop("transfers", OMIT))

        daemon_metrics = cls(
            connections=connections,
            sessions=sessions,
            processes=processes,
            retained_output_bytes=retained_output_bytes,
            transfers=transfers,
        )

        return daemon_metrics
