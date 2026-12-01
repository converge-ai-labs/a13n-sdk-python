from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.delivery import Delivery
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.message_payload import MessagePayload
    from ..models.run_options import RunOptions


T = TypeVar("T", bound="EntryUpdate")


@_attrs_define(repr=False)
class EntryUpdate:
    """Pending entries only; the original request digest never changes.

    Attributes:
        agent_revision_id (None | str | Omit):
        delivery (Delivery | None | Omit):
        options (None | RunOptions | Omit):
        payload (MessagePayload | None | Omit):
    """

    agent_revision_id: str | Omit | None = OMIT
    delivery: Delivery | Omit | None = OMIT
    options: RunOptions | Omit | None = OMIT
    payload: MessagePayload | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.message_payload import MessagePayload
        from ..models.run_options import RunOptions

        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        delivery: str | Omit | None
        if isinstance(self.delivery, Omit):
            delivery = OMIT
        elif isinstance(self.delivery, Delivery):
            delivery = self.delivery.value
        else:
            delivery = self.delivery

        options: dict[str, Any] | Omit | None
        if isinstance(self.options, Omit):
            options = OMIT
        elif isinstance(self.options, RunOptions):
            options = self.options.to_dict()
        else:
            options = self.options

        payload: dict[str, Any] | Omit | None
        if isinstance(self.payload, Omit):
            payload = OMIT
        elif isinstance(self.payload, MessagePayload):
            payload = self.payload.to_dict()
        else:
            payload = self.payload

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if delivery is not OMIT:
            field_dict["delivery"] = delivery
        if options is not OMIT:
            field_dict["options"] = options
        if payload is not OMIT:
            field_dict["payload"] = payload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_payload import MessagePayload
        from ..models.run_options import RunOptions

        d = dict(src_dict)

        def _parse_agent_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id", OMIT))

        def _parse_delivery(data: object) -> Delivery | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_0 = Delivery(data)

                return delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Delivery | Omit | None, data)

        delivery = _parse_delivery(d.pop("delivery", OMIT))

        def _parse_options(data: object) -> RunOptions | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                options_type_0 = RunOptions.from_dict(data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RunOptions | Omit | None, data)

        options = _parse_options(d.pop("options", OMIT))

        def _parse_payload(data: object) -> MessagePayload | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payload_type_0 = MessagePayload.from_dict(data)

                return payload_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MessagePayload | Omit | None, data)

        payload = _parse_payload(d.pop("payload", OMIT))

        entry_update = cls(
            agent_revision_id=agent_revision_id,
            delivery=delivery,
            options=options,
            payload=payload,
        )

        return entry_update
