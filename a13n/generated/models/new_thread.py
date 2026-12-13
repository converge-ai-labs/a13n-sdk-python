from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.delivery import Delivery
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.browser_binding import BrowserBinding
    from ..models.execution_override import ExecutionOverride
    from ..models.mcp_headers import McpHeaders
    from ..models.memory_mount import MemoryMount
    from ..models.message_history_item import MessageHistoryItem
    from ..models.message_payload import MessagePayload
    from ..models.mount_create import MountCreate
    from ..models.run_options_input import RunOptionsInput
    from ..models.session_create import SessionCreate


T = TypeVar("T", bound="NewThread")


@_attrs_define(repr=False)
class NewThread:
    """
    Attributes:
        agent_id (str):
        input_ (MessagePayload):
        agent_revision_id (None | str | Omit):
        browser_binding (BrowserBinding | None | str | Omit):
        browser_bindings (list[BrowserBinding | str] | Omit):
        delivery (Delivery | Omit):
        environments (list[MountCreate] | Omit):
        execution (ExecutionOverride | None | Omit):
        kind (Literal['message'] | Omit):
        mcp_headers (McpHeaders | Omit):
        memories (list[MemoryMount] | Omit):
        message_history (list[MessageHistoryItem] | Omit): Pydantic AI ModelMessage JSON objects, validated by the
            Service. Imports completed user text, model text and closed tool-call/JSON-result exchanges; no instructions,
            media or suspended execution. At most 256 messages and 256 KiB of normalized JSON.
        options (RunOptionsInput | Omit): What a message may choose for the run it starts. A steer joins a run with the
            defaults or equal options.
        session (None | SessionCreate | Omit):
        session_id (None | str | Omit):
    """

    agent_id: str
    input_: MessagePayload
    agent_revision_id: str | Omit | None = OMIT
    browser_binding: BrowserBinding | str | Omit | None = OMIT
    browser_bindings: list[BrowserBinding | str] | Omit = OMIT
    delivery: Delivery | Omit = OMIT
    environments: list[MountCreate] | Omit = OMIT
    execution: ExecutionOverride | Omit | None = OMIT
    kind: Literal["message"] | Omit = OMIT
    mcp_headers: McpHeaders | Omit = OMIT
    memories: list[MemoryMount] | Omit = OMIT
    message_history: list[MessageHistoryItem] | Omit = OMIT
    options: RunOptionsInput | Omit = OMIT
    session: SessionCreate | Omit | None = OMIT
    session_id: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.browser_binding import BrowserBinding
        from ..models.execution_override import ExecutionOverride
        from ..models.session_create import SessionCreate

        agent_id = self.agent_id

        input_ = self.input_.to_dict()

        agent_revision_id: str | Omit | None
        if isinstance(self.agent_revision_id, Omit):
            agent_revision_id = OMIT
        else:
            agent_revision_id = self.agent_revision_id

        browser_binding: dict[str, Any] | str | Omit | None
        if isinstance(self.browser_binding, Omit):
            browser_binding = OMIT
        elif isinstance(self.browser_binding, BrowserBinding):
            browser_binding = self.browser_binding.to_dict()
        else:
            browser_binding = self.browser_binding

        browser_bindings: list[dict[str, Any] | str] | Omit = OMIT
        if not isinstance(self.browser_bindings, Omit):
            browser_bindings = []
            for componentsschemas_browser_bindings_input_input_item_data in self.browser_bindings:
                componentsschemas_browser_bindings_input_input_item: dict[str, Any] | str
                if isinstance(componentsschemas_browser_bindings_input_input_item_data, BrowserBinding):
                    componentsschemas_browser_bindings_input_input_item = (
                        componentsschemas_browser_bindings_input_input_item_data.to_dict()
                    )
                else:
                    componentsschemas_browser_bindings_input_input_item = (
                        componentsschemas_browser_bindings_input_input_item_data
                    )
                browser_bindings.append(componentsschemas_browser_bindings_input_input_item)

        delivery: str | Omit = OMIT
        if not isinstance(self.delivery, Omit):
            delivery = self.delivery.value

        environments: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.environments, Omit):
            environments = []
            for componentsschemas_initial_mounts_item_data in self.environments:
                componentsschemas_initial_mounts_item = componentsschemas_initial_mounts_item_data.to_dict()
                environments.append(componentsschemas_initial_mounts_item)

        execution: dict[str, Any] | Omit | None
        if isinstance(self.execution, Omit):
            execution = OMIT
        elif isinstance(self.execution, ExecutionOverride):
            execution = self.execution.to_dict()
        else:
            execution = self.execution

        kind = self.kind

        mcp_headers: dict[str, Any] | Omit = OMIT
        if not isinstance(self.mcp_headers, Omit):
            mcp_headers = self.mcp_headers.to_dict()

        memories: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.memories, Omit):
            memories = []
            for memories_item_data in self.memories:
                memories_item = memories_item_data.to_dict()
                memories.append(memories_item)

        message_history: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.message_history, Omit):
            message_history = []
            for componentsschemas_message_history_item_data in self.message_history:
                componentsschemas_message_history_item = componentsschemas_message_history_item_data.to_dict()
                message_history.append(componentsschemas_message_history_item)

        options: dict[str, Any] | Omit = OMIT
        if not isinstance(self.options, Omit):
            options = self.options.to_dict()

        session: dict[str, Any] | Omit | None
        if isinstance(self.session, Omit):
            session = OMIT
        elif isinstance(self.session, SessionCreate):
            session = self.session.to_dict()
        else:
            session = self.session

        session_id: str | Omit | None
        if isinstance(self.session_id, Omit):
            session_id = OMIT
        else:
            session_id = self.session_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "input": input_,
            }
        )
        if agent_revision_id is not OMIT:
            field_dict["agent_revision_id"] = agent_revision_id
        if browser_binding is not OMIT:
            field_dict["browser_binding"] = browser_binding
        if browser_bindings is not OMIT:
            field_dict["browser_bindings"] = browser_bindings
        if delivery is not OMIT:
            field_dict["delivery"] = delivery
        if environments is not OMIT:
            field_dict["environments"] = environments
        if execution is not OMIT:
            field_dict["execution"] = execution
        if kind is not OMIT:
            field_dict["kind"] = kind
        if mcp_headers is not OMIT:
            field_dict["mcp_headers"] = mcp_headers
        if memories is not OMIT:
            field_dict["memories"] = memories
        if message_history is not OMIT:
            field_dict["message_history"] = message_history
        if options is not OMIT:
            field_dict["options"] = options
        if session is not OMIT:
            field_dict["session"] = session
        if session_id is not OMIT:
            field_dict["session_id"] = session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.browser_binding import BrowserBinding
        from ..models.execution_override import ExecutionOverride
        from ..models.mcp_headers import McpHeaders
        from ..models.memory_mount import MemoryMount
        from ..models.message_history_item import MessageHistoryItem
        from ..models.message_payload import MessagePayload
        from ..models.mount_create import MountCreate
        from ..models.run_options_input import RunOptionsInput
        from ..models.session_create import SessionCreate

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

        def _parse_browser_binding(data: object) -> BrowserBinding | str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            from a13n._union import choose_union

            branch = choose_union(data, "0088f9302a66")
            if branch == 0:
                return cast(str, data)
            if branch == 1:
                if not isinstance(data, dict):
                    raise ValueError("Value does not match its Service union branch")
                componentsschemas_browser_binding_input_input_type_1 = BrowserBinding.from_dict(data)

                return componentsschemas_browser_binding_input_input_type_1
            raise ValueError("Value does not match its Service union branch")

        browser_binding = _parse_browser_binding(d.pop("browser_binding", OMIT))

        _browser_bindings = d.pop("browser_bindings", OMIT)
        browser_bindings: list[BrowserBinding | str] | Omit = OMIT
        if _browser_bindings is not OMIT:
            browser_bindings = []
            for componentsschemas_browser_bindings_input_input_item_data in _browser_bindings:

                def _parse_componentsschemas_browser_bindings_input_input_item(data: object) -> BrowserBinding | str:
                    from a13n._union import choose_union

                    branch = choose_union(data, "944e10f4d832")
                    if branch == 0:
                        return cast(str, data)
                    if branch == 1:
                        if not isinstance(data, dict):
                            raise ValueError("Value does not match its Service union branch")
                        componentsschemas_browser_binding_input_input_type_1 = BrowserBinding.from_dict(data)

                        return componentsschemas_browser_binding_input_input_type_1
                    raise ValueError("Value does not match its Service union branch")

                componentsschemas_browser_bindings_input_input_item = (
                    _parse_componentsschemas_browser_bindings_input_input_item(
                        componentsschemas_browser_bindings_input_input_item_data
                    )
                )

                browser_bindings.append(componentsschemas_browser_bindings_input_input_item)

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

        def _parse_execution(data: object) -> ExecutionOverride | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            execution_type_0 = ExecutionOverride.from_dict(data)

            return execution_type_0

        execution = _parse_execution(d.pop("execution", OMIT))

        kind = d.pop("kind", OMIT)
        if not isinstance(kind, Omit) and (kind != "message" or type(kind) is not str):
            raise ValueError("kind does not match its Service const")
        kind = cast(Literal["message"] | Omit, kind)

        _mcp_headers = d.pop("mcp_headers", OMIT)
        mcp_headers: McpHeaders | Omit
        if isinstance(_mcp_headers, Omit):
            mcp_headers = OMIT
        else:
            mcp_headers = McpHeaders.from_dict(_mcp_headers)

        _memories = d.pop("memories", OMIT)
        memories: list[MemoryMount] | Omit = OMIT
        if _memories is not OMIT:
            memories = []
            for memories_item_data in _memories:
                memories_item = MemoryMount.from_dict(memories_item_data)

                memories.append(memories_item)

        _message_history = d.pop("message_history", OMIT)
        message_history: list[MessageHistoryItem] | Omit = OMIT
        if _message_history is not OMIT:
            message_history = []
            for componentsschemas_message_history_item_data in _message_history:
                componentsschemas_message_history_item = MessageHistoryItem.from_dict(
                    componentsschemas_message_history_item_data
                )

                message_history.append(componentsschemas_message_history_item)

        _options = d.pop("options", OMIT)
        options: RunOptionsInput | Omit
        if isinstance(_options, Omit):
            options = OMIT
        else:
            options = RunOptionsInput.from_dict(_options)

        def _parse_session(data: object) -> SessionCreate | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            if not isinstance(data, dict):
                raise ValueError("Value does not match its Service union branch")
            session_type_0 = SessionCreate.from_dict(data)

            return session_type_0

        session = _parse_session(d.pop("session", OMIT))

        def _parse_session_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        session_id = _parse_session_id(d.pop("session_id", OMIT))

        new_thread = cls(
            agent_id=agent_id,
            input_=input_,
            agent_revision_id=agent_revision_id,
            browser_binding=browser_binding,
            browser_bindings=browser_bindings,
            delivery=delivery,
            environments=environments,
            execution=execution,
            kind=kind,
            mcp_headers=mcp_headers,
            memories=memories,
            message_history=message_history,
            options=options,
            session=session,
            session_id=session_id,
        )

        return new_thread
