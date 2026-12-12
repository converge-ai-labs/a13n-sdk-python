from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.browser_binding import BrowserBinding
    from ..models.memory_mount import MemoryMount
    from ..models.message_payload import MessagePayload
    from ..models.mount_create import MountCreate
    from ..models.run_options_output import RunOptionsOutput


T = TypeVar("T", bound="ScheduleInvocationOutput")


@_attrs_define(repr=False)
class ScheduleInvocationOutput:
    """
    Attributes:
        agent_id (str):
        agent_revision_id (None | str):
        payload (MessagePayload):
        browser_binding (BrowserBinding | None | Omit):
        browser_bindings (list[BrowserBinding] | Omit):
        environments (list[MountCreate] | Omit):
        memories (list[MemoryMount] | Omit):
        options (RunOptionsOutput | Omit): What a message may choose for the run it starts. A steer joins a run with
            the defaults or equal options.
    """

    agent_id: str
    agent_revision_id: str | None
    payload: MessagePayload
    browser_binding: BrowserBinding | Omit | None = OMIT
    browser_bindings: list[BrowserBinding] | Omit = OMIT
    environments: list[MountCreate] | Omit = OMIT
    memories: list[MemoryMount] | Omit = OMIT
    options: RunOptionsOutput | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.browser_binding import BrowserBinding

        agent_id = self.agent_id

        agent_revision_id: str | None
        agent_revision_id = self.agent_revision_id

        payload = self.payload.to_dict()

        browser_binding: dict[str, Any] | Omit | None
        if isinstance(self.browser_binding, Omit):
            browser_binding = OMIT
        elif isinstance(self.browser_binding, BrowserBinding):
            browser_binding = self.browser_binding.to_dict()
        else:
            browser_binding = self.browser_binding

        browser_bindings: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.browser_bindings, Omit):
            browser_bindings = []
            for componentsschemas_browser_bindings_input_output_item_data in self.browser_bindings:
                componentsschemas_browser_bindings_input_output_item = (
                    componentsschemas_browser_bindings_input_output_item_data.to_dict()
                )
                browser_bindings.append(componentsschemas_browser_bindings_input_output_item)

        environments: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.environments, Omit):
            environments = []
            for componentsschemas_initial_mounts_item_data in self.environments:
                componentsschemas_initial_mounts_item = componentsschemas_initial_mounts_item_data.to_dict()
                environments.append(componentsschemas_initial_mounts_item)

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
                "agent_revision_id": agent_revision_id,
                "payload": payload,
            }
        )
        if browser_binding is not OMIT:
            field_dict["browser_binding"] = browser_binding
        if browser_bindings is not OMIT:
            field_dict["browser_bindings"] = browser_bindings
        if environments is not OMIT:
            field_dict["environments"] = environments
        if memories is not OMIT:
            field_dict["memories"] = memories
        if options is not OMIT:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser_binding import BrowserBinding
        from ..models.memory_mount import MemoryMount
        from ..models.message_payload import MessagePayload
        from ..models.mount_create import MountCreate
        from ..models.run_options_output import RunOptionsOutput

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        def _parse_agent_revision_id(data: object) -> str | None:
            if data is None:
                return data
            return cast(str | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id"))

        payload = MessagePayload.from_dict(d.pop("payload"))

        def _parse_browser_binding(data: object) -> BrowserBinding | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                browser_binding_type_0 = BrowserBinding.from_dict(data)

                return browser_binding_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BrowserBinding | Omit | None, data)

        browser_binding = _parse_browser_binding(d.pop("browser_binding", OMIT))

        _browser_bindings = d.pop("browser_bindings", OMIT)
        browser_bindings: list[BrowserBinding] | Omit = OMIT
        if _browser_bindings is not OMIT:
            browser_bindings = []
            for componentsschemas_browser_bindings_input_output_item_data in _browser_bindings:
                componentsschemas_browser_bindings_input_output_item = BrowserBinding.from_dict(
                    componentsschemas_browser_bindings_input_output_item_data
                )

                browser_bindings.append(componentsschemas_browser_bindings_input_output_item)

        _environments = d.pop("environments", OMIT)
        environments: list[MountCreate] | Omit = OMIT
        if _environments is not OMIT:
            environments = []
            for componentsschemas_initial_mounts_item_data in _environments:
                componentsschemas_initial_mounts_item = MountCreate.from_dict(
                    componentsschemas_initial_mounts_item_data
                )

                environments.append(componentsschemas_initial_mounts_item)

        _memories = d.pop("memories", OMIT)
        memories: list[MemoryMount] | Omit = OMIT
        if _memories is not OMIT:
            memories = []
            for memories_item_data in _memories:
                memories_item = MemoryMount.from_dict(memories_item_data)

                memories.append(memories_item)

        _options = d.pop("options", OMIT)
        options: RunOptionsOutput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsOutput.from_dict(_options)

        schedule_invocation_output = cls(
            agent_id=agent_id,
            agent_revision_id=agent_revision_id,
            payload=payload,
            browser_binding=browser_binding,
            browser_bindings=browser_bindings,
            environments=environments,
            memories=memories,
            options=options,
        )

        return schedule_invocation_output
