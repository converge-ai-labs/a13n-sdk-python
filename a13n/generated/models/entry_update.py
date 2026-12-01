from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.delivery import Delivery
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.message_payload import MessagePayload
    from ..models.run_options_input import RunOptionsInput


T = TypeVar("T", bound="EntryUpdate")


@_attrs_define(repr=False)
class EntryUpdate:
    """Pending entries only; the original request digest never changes.

    Attributes:
        agent_revision_id (None | str | Omit):
        delivery (Delivery | None | Omit):
        input_ (MessagePayload | None | Omit):
        options (None | RunOptionsInput | Omit):
    """

    agent_revision_id: str | Omit | None = OMIT
    delivery: Delivery | Omit | None = OMIT
    input_: MessagePayload | Omit | None = OMIT
    options: RunOptionsInput | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.message_payload import MessagePayload
        from ..models.run_options_input import RunOptionsInput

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

        input_: dict[str, Any] | Omit | None
        if isinstance(self.input_, Omit):
            input_ = OMIT
        elif isinstance(self.input_, MessagePayload):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_

        options: dict[str, Any] | Omit | None
        if isinstance(self.options, Omit):
            options = OMIT
        elif isinstance(self.options, RunOptionsInput):
            options = self.options.to_dict()
        else:
            options = self.options

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if delivery is not OMIT:
            field_dict["delivery"] = delivery
        if input_ is not OMIT:
            field_dict["input"] = input_
        if options is not OMIT:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_payload import MessagePayload
        from ..models.run_options_input import RunOptionsInput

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

        def _parse_input_(data: object) -> MessagePayload | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_type_0 = MessagePayload.from_dict(data)

                return input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MessagePayload | Omit | None, data)

        input_ = _parse_input_(d.pop("input", OMIT))

        def _parse_options(data: object) -> RunOptionsInput | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                options_type_0 = RunOptionsInput.from_dict(data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(RunOptionsInput | Omit | None, data)

        options = _parse_options(d.pop("options", OMIT))

        entry_update = cls(
            agent_revision_id=agent_revision_id,
            delivery=delivery,
            input_=input_,
            options=options,
        )

        return entry_update
