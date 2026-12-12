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
        delivery (Delivery | Omit):
        input_ (MessagePayload | Omit):
        options (RunOptionsInput | Omit): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
    """

    agent_revision_id: str | Omit | None = OMIT
    delivery: Delivery | Omit = OMIT
    input_: MessagePayload | Omit = OMIT
    options: RunOptionsInput | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        delivery: str | Omit = OMIT
        if not isinstance(self.delivery, Omit):
            delivery = self.delivery.value

        input_: dict[str, Any] | Omit = OMIT
        if not isinstance(self.input_, Omit):
            input_ = self.input_.to_dict()

        options: dict[str, Any] | Omit = OMIT
        if not isinstance(self.options, Omit):
            options = self.options.to_dict()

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

        _delivery = d.pop("delivery", OMIT)
        delivery: Delivery | Omit
        if isinstance(_delivery, Omit):
            delivery = OMIT
        else:
            delivery = Delivery(_delivery)

        _input_ = d.pop("input", OMIT)
        input_: MessagePayload | Omit
        if isinstance(_input_, Omit):
            input_ = OMIT
        else:
            input_ = MessagePayload.from_dict(_input_)

        _options = d.pop("options", OMIT)
        options: RunOptionsInput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsInput.from_dict(_options)

        entry_update = cls(
            agent_revision_id=agent_revision_id,
            delivery=delivery,
            input_=input_,
            options=options,
        )

        return entry_update
