from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.transport import Transport
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.memory_mount import MemoryMount
    from ..models.mount_create import MountCreate
    from ..models.run_options_input import RunOptionsInput
    from ..models.session_memory_settings import SessionMemorySettings
    from ..models.usage_limit import UsageLimit


T = TypeVar("T", bound="RealtimeSessionCreate")


@_attrs_define(repr=False)
class RealtimeSessionCreate:
    """
    Attributes:
        agent_id (str):
        agent_revision_id (None | str | Omit):
        audio (bool | Omit):
        draft (str | Omit):
        draft_asset_ids (list[str] | Omit):
        environments (list[MountCreate] | Omit):
        fork_run_id (None | str | Omit):
        fresh_environments (bool | Omit):
        max_duration_seconds (int | None | Omit):
        max_usage (None | Omit | UsageLimit):
        memories (list[MemoryMount] | Omit):
        memory (None | SessionMemorySettings | Omit):
        options (RunOptionsInput | Omit): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
        thread_id (None | str | Omit):
        transport (Transport | Omit):
    """

    agent_id: str
    agent_revision_id: str | Omit | None = OMIT
    audio: bool | Omit = OMIT
    draft: str | Omit = OMIT
    draft_asset_ids: list[str] | Omit = OMIT
    environments: list[MountCreate] | Omit = OMIT
    fork_run_id: str | Omit | None = OMIT
    fresh_environments: bool | Omit = OMIT
    max_duration_seconds: int | Omit | None = OMIT
    max_usage: Omit | UsageLimit | None = OMIT
    memories: list[MemoryMount] | Omit = OMIT
    memory: SessionMemorySettings | Omit | None = OMIT
    options: RunOptionsInput | Omit = OMIT
    thread_id: str | Omit | None = OMIT
    transport: Transport | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.usage_limit import UsageLimit

        agent_id = self.agent_id

        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        audio = self.audio

        draft = self.draft

        draft_asset_ids: list[str] | Omit = OMIT
        if not isinstance(self.draft_asset_ids, Omit):
            draft_asset_ids = self.draft_asset_ids

        environments: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.environments, Omit):
            environments = []
            for componentsschemas_initial_mounts_item_data in self.environments:
                componentsschemas_initial_mounts_item = componentsschemas_initial_mounts_item_data.to_dict()
                environments.append(componentsschemas_initial_mounts_item)

        fork_run_id: str | Omit | None
        if isinstance(self.fork_run_id, Omit):
            fork_run_id = OMIT
        else:
            fork_run_id = self.fork_run_id

        fresh_environments = self.fresh_environments

        max_duration_seconds: int | Omit | None
        if isinstance(self.max_duration_seconds, Omit):
            max_duration_seconds = OMIT
        else:
            max_duration_seconds = self.max_duration_seconds

        max_usage: dict[str, Any] | Omit | None
        if isinstance(self.max_usage, Omit):
            max_usage = OMIT
        elif isinstance(self.max_usage, UsageLimit):
            max_usage = self.max_usage.to_dict()
        else:
            max_usage = self.max_usage

        memories: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.memories, Omit):
            memories = []
            for memories_item_data in self.memories:
                memories_item = memories_item_data.to_dict()
                memories.append(memories_item)

        memory: dict[str, Any] | Omit | None
        if isinstance(self.memory, Omit):
            memory = OMIT
        elif isinstance(self.memory, SessionMemorySettings):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        options: dict[str, Any] | Omit = OMIT
        if not isinstance(self.options, Omit):
            options = self.options.to_dict()

        thread_id: str | Omit | None
        if isinstance(self.thread_id, Omit):
            thread_id = OMIT
        else:
            thread_id = self.thread_id

        transport: str | Omit = OMIT
        if not isinstance(self.transport, Omit):
            transport = self.transport.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
            }
        )
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if audio is not OMIT:
            field_dict["audio"] = audio
        if draft is not OMIT:
            field_dict["draft"] = draft
        if draft_asset_ids is not OMIT:
            field_dict["draft_asset_ids"] = draft_asset_ids
        if environments is not OMIT:
            field_dict["environments"] = environments
        if fork_run_id is not OMIT:
            field_dict["fork_run_id"] = fork_run_id
        if fresh_environments is not OMIT:
            field_dict["fresh_environments"] = fresh_environments
        if max_duration_seconds is not OMIT:
            field_dict["max_duration_seconds"] = max_duration_seconds
        if max_usage is not OMIT:
            field_dict["max_usage"] = max_usage
        if memories is not OMIT:
            field_dict["memories"] = memories
        if memory is not OMIT:
            field_dict["memory"] = memory
        if options is not OMIT:
            field_dict["options"] = options
        if thread_id is not OMIT:
            field_dict["thread_id"] = thread_id
        if transport is not OMIT:
            field_dict["transport"] = transport

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_mount import MemoryMount
        from ..models.mount_create import MountCreate
        from ..models.run_options_input import RunOptionsInput
        from ..models.session_memory_settings import SessionMemorySettings
        from ..models.usage_limit import UsageLimit

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        def _parse_agent_revision_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        agent_revision_id = _parse_agent_revision_id(d.pop("agent_revision_id", OMIT))

        audio = d.pop("audio", OMIT)

        draft = d.pop("draft", OMIT)

        draft_asset_ids = cast(list[str], d.pop("draft_asset_ids", OMIT))

        _environments = d.pop("environments", OMIT)
        environments: list[MountCreate] | Omit = OMIT
        if _environments is not OMIT:
            environments = []
            for componentsschemas_initial_mounts_item_data in _environments:
                componentsschemas_initial_mounts_item = MountCreate.from_dict(
                    componentsschemas_initial_mounts_item_data
                )

                environments.append(componentsschemas_initial_mounts_item)

        def _parse_fork_run_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        fork_run_id = _parse_fork_run_id(d.pop("fork_run_id", OMIT))

        fresh_environments = d.pop("fresh_environments", OMIT)

        def _parse_max_duration_seconds(data: object) -> int | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(int | Omit | None, data)

        max_duration_seconds = _parse_max_duration_seconds(d.pop("max_duration_seconds", OMIT))

        def _parse_max_usage(data: object) -> Omit | UsageLimit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                max_usage_type_0 = UsageLimit.from_dict(data)

                return max_usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Omit | UsageLimit | None, data)

        max_usage = _parse_max_usage(d.pop("max_usage", OMIT))

        _memories = d.pop("memories", OMIT)
        memories: list[MemoryMount] | Omit = OMIT
        if _memories is not OMIT:
            memories = []
            for memories_item_data in _memories:
                memories_item = MemoryMount.from_dict(memories_item_data)

                memories.append(memories_item)

        def _parse_memory(data: object) -> SessionMemorySettings | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                memory_type_0 = SessionMemorySettings.from_dict(data)

                return memory_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SessionMemorySettings | Omit | None, data)

        memory = _parse_memory(d.pop("memory", OMIT))

        _options = d.pop("options", OMIT)
        options: RunOptionsInput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsInput.from_dict(_options)

        def _parse_thread_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        thread_id = _parse_thread_id(d.pop("thread_id", OMIT))

        _transport = d.pop("transport", OMIT)
        transport: Transport | Omit
        if isinstance(_transport, Omit):
            transport = OMIT
        else:
            transport = Transport(_transport)

        realtime_session_create = cls(
            agent_id=agent_id,
            agent_revision_id=agent_revision_id,
            audio=audio,
            draft=draft,
            draft_asset_ids=draft_asset_ids,
            environments=environments,
            fork_run_id=fork_run_id,
            fresh_environments=fresh_environments,
            max_duration_seconds=max_duration_seconds,
            max_usage=max_usage,
            memories=memories,
            memory=memory,
            options=options,
            thread_id=thread_id,
            transport=transport,
        )

        return realtime_session_create
