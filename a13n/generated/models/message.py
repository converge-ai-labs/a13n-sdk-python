from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.delivery import Delivery
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.message_payload import MessagePayload
    from ..models.run_options_input import RunOptionsInput


T = TypeVar("T", bound="Message")


@_attrs_define(repr=False)
class Message:
    """
    Attributes:
        agent_id (str):
        input_ (MessagePayload):
        agent_revision_id (None | str | Omit):
        delivery (Delivery | Omit):
        kind (Literal['message'] | Omit):
        options (RunOptionsInput | Omit): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
    """

    agent_id: str
    input_: MessagePayload
    agent_revision_id: str | Omit | None = OMIT
    delivery: Delivery | Omit = OMIT
    kind: Literal["message"] | Omit = OMIT
    options: RunOptionsInput | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        input_ = self.input_.to_dict()

        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        delivery: str | Omit = OMIT
        if not isinstance(self.delivery, Omit):
            delivery = self.delivery.value

        kind = self.kind

        options: dict[str, Any] | Omit = OMIT
        if not isinstance(self.options, Omit):
            options = self.options.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "input": input_,
            }
        )
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if delivery is not OMIT:
            field_dict["delivery"] = delivery
        if kind is not OMIT:
            field_dict["kind"] = kind
        if options is not OMIT:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_payload import MessagePayload
        from ..models.run_options_input import RunOptionsInput

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        input_ = MessagePayload.from_dict(d.pop("input"))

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

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "message" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["message"] | Omit, kind)

        _options = d.pop("options", OMIT)
        options: RunOptionsInput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsInput.from_dict(_options)

        message = cls(
            agent_id=agent_id,
            input_=input_,
            agent_revision_id=agent_revision_id,
            delivery=delivery,
            kind=kind,
            options=options,
        )

        return message
