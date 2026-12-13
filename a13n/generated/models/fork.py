from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.delivery import Delivery
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.memory_mount import MemoryMount
    from ..models.message_payload import MessagePayload
    from ..models.mount_create import MountCreate
    from ..models.run_options_input import RunOptionsInput


T = TypeVar("T", bound="Fork")


@_attrs_define(repr=False)
class Fork:
    """
    Attributes:
        agent_id (str):
        input_ (MessagePayload):
        agent_revision_id (None | str | Omit):
        delivery (Delivery | Omit):
        environments (list[MountCreate] | Omit):
        fresh_environments (bool | Omit):
        kind (Literal['message'] | Omit):
        memories (list[MemoryMount] | Omit):
        options (RunOptionsInput | Omit): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
    """

    agent_id: str
    input_: MessagePayload
    agent_revision_id: str | Omit | None = OMIT
    delivery: Delivery | Omit = OMIT
    environments: list[MountCreate] | Omit = OMIT
    fresh_environments: bool | Omit = OMIT
    kind: Literal["message"] | Omit = OMIT
    memories: list[MemoryMount] | Omit = OMIT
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

        environments: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.environments, Omit):
            environments = []
            for componentsschemas_initial_mounts_item_data in self.environments:
                componentsschemas_initial_mounts_item = componentsschemas_initial_mounts_item_data.to_dict()
                environments.append(componentsschemas_initial_mounts_item)

        fresh_environments = self.fresh_environments

        kind = self.kind

        memories: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.memories, Omit):
            memories = []
            for memories_item_data in self.memories:
                memories_item = memories_item_data.to_dict()
                memories.append(memories_item)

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
        if environments is not OMIT:
            field_dict["environments"] = environments
        if fresh_environments is not OMIT:
            field_dict["fresh_environments"] = fresh_environments
        if kind is not OMIT:
            field_dict["kind"] = kind
        if memories is not OMIT:
            field_dict["memories"] = memories
        if options is not OMIT:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_mount import MemoryMount
        from ..models.message_payload import MessagePayload
        from ..models.mount_create import MountCreate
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

        _environments = d.pop("environments", OMIT)
        environments: list[MountCreate] | Omit = OMIT
        if _environments is not OMIT:
            environments = []
            for componentsschemas_initial_mounts_item_data in _environments:
                componentsschemas_initial_mounts_item = MountCreate.from_dict(
                    componentsschemas_initial_mounts_item_data
                )

                environments.append(componentsschemas_initial_mounts_item)

        fresh_environments = d.pop("fresh_environments", OMIT)

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "message" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["message"] | Omit, kind)

        _memories = d.pop("memories", OMIT)
        memories: list[MemoryMount] | Omit = OMIT
        if _memories is not OMIT:
            memories = []
            for memories_item_data in _memories:
                memories_item = MemoryMount.from_dict(memories_item_data)

                memories.append(memories_item)

        _options = d.pop("options", OMIT)
        options: RunOptionsInput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsInput.from_dict(_options)

        fork = cls(
            agent_id=agent_id,
            input_=input_,
            agent_revision_id=agent_revision_id,
            delivery=delivery,
            environments=environments,
            fresh_environments=fresh_environments,
            kind=kind,
            memories=memories,
            options=options,
        )

        return fork
