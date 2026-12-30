"""Generated Service resource tree. Do not edit; run make generate."""

from __future__ import annotations

import builtins
import datetime
from contextlib import AbstractAsyncContextManager
from typing import TYPE_CHECKING, Any, Literal

import httpx

from .._interaction import (
    AgentMethods,
    AssetMethods,
    ExecutionMethods,
    InboxMethods,
    McpMethods,
    RealtimeMethods,
    RunMethods,
)
from .._resources import CursorPage, RawResponse, Resource
from . import models as wire
from .types import OMIT, File, Omit

if TYPE_CHECKING:
    from ..session_streaming import SessionStream
    from ..streaming import ThreadStream


class ServiceResources(Resource):
    async def health(self) -> wire.HealthResponseHealth | None:
        from .api.default import health as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed

    async def ready(self) -> Any | None:
        from .api.default import ready as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed

    @property
    def auth(self) -> Auth:
        return Auth(self._client, self._bindings)

    @property
    def environments(self) -> Environments:
        return Environments(self._client, self._bindings)

    @property
    def threads(self) -> Threads:
        return Threads(self._client, self._bindings)

    @property
    def memories(self) -> Memories:
        return Memories(self._client, self._bindings)

    @property
    def agents(self) -> Agents:
        return Agents(self._client, self._bindings)

    @property
    def schedules(self) -> Schedules:
        return Schedules(self._client, self._bindings)

    @property
    def skills(self) -> Skills:
        return Skills(self._client, self._bindings)

    @property
    def workspaces(self) -> Workspaces:
        return Workspaces(self._client, self._bindings)

    @property
    def browsers(self) -> Browsers:
        return Browsers(self._client, self._bindings)

    @property
    def connections(self) -> Connections:
        return Connections(self._client, self._bindings)

    @property
    def providers(self) -> Providers:
        return Providers(self._client, self._bindings)

    @property
    def runs(self) -> Runs:
        return Runs(self._client, self._bindings)

    @property
    def organizations(self) -> Organizations:
        return Organizations(self._client, self._bindings)

    @property
    def users(self) -> Users:
        return Users(self._client, self._bindings)

    @property
    def findings(self) -> Findings:
        return Findings(self._client, self._bindings)

    @property
    def usage(self) -> Usage:
        return Usage(self._client, self._bindings)

    @property
    def assets(self) -> Assets:
        return Assets(self._client, self._bindings)

    @property
    def budgets(self) -> Budgets:
        return Budgets(self._client, self._bindings)

    @property
    def connectors(self) -> Connectors:
        return Connectors(self._client, self._bindings)

    @property
    def metrics(self) -> Metrics:
        return Metrics(self._client, self._bindings)

    @property
    def models(self) -> Models:
        return Models(self._client, self._bindings)

    @property
    def realtime(self) -> Realtime:
        return Realtime(self._client, self._bindings)

    @property
    def secret_stores(self) -> SecretStores:
        return SecretStores(self._client, self._bindings)

    @property
    def sessions(self) -> Sessions:
        return Sessions(self._client, self._bindings)

    @property
    def subscriptions(self) -> Subscriptions:
        return Subscriptions(self._client, self._bindings)

    @property
    def traces(self) -> Traces:
        return Traces(self._client, self._bindings)


class Auth(Resource):
    async def bootstrap(self, *, body: wire.BootstrapInput) -> wire.LoginOutput:
        from .api.auth import bootstrap_administrator as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200,), False, "none"
            )
        ).parsed

    async def logout(self) -> Any | wire.LogoutRedirect:
        from .api.auth import logout as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200, 204), False, "none")
        ).parsed

    async def login(self, *, body: wire.LoginInput) -> wire.LoginOutput:
        from .api.auth import password_login as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200,), False, "none"
            )
        ).parsed

    @property
    def invitations(self) -> AuthInvitations:
        return AuthInvitations(self._client, self._bindings)

    @property
    def configuration(self) -> AuthConfiguration:
        return AuthConfiguration(self._client, self._bindings)

    @property
    def email_change(self) -> AuthEmailChange:
        return AuthEmailChange(self._client, self._bindings)

    @property
    def password_reset(self) -> AuthPasswordReset:
        return AuthPasswordReset(self._client, self._bindings)

    @property
    def invite_links(self) -> AuthInviteLinks:
        return AuthInviteLinks(self._client, self._bindings)

    @property
    def session(self) -> AuthSession:
        return AuthSession(self._client, self._bindings)


class AuthInvitations(Resource):
    def __call__(self, invitation_id: str) -> AuthInvitationsInvitationId:
        return AuthInvitationsInvitationId(self._client, self._bind("invitation_id", invitation_id))


class AuthInvitationsInvitationId(Resource):
    async def accept(self, *, body: wire.InvitationAccept) -> wire.LoginOutput:
        from .api.auth import accept as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, invitation_id=self._bindings["invitation_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class Environments(Resource):
    async def create(
        self, *, body: wire.ExternalTargetCreate | wire.InlineEnvironmentCreate | wire.ManagedEnvironmentCreate
    ) -> wire.EnvironmentView:
        from .api.environments import create_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        status: str | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.EnvironmentPage, wire.EnvironmentView]:
        from .api.environments import list_environments as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(status=status, app_id=app_id, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, environment_id: str) -> EnvironmentsEnvironmentId:
        return EnvironmentsEnvironmentId(self._client, self._bind("environment_id", environment_id))

    @property
    def clients(self) -> EnvironmentsClients:
        return EnvironmentsClients(self._client, self._bindings)

    @property
    def egress_credentials(self) -> EnvironmentsEgressCredentials:
        return EnvironmentsEgressCredentials(self._client, self._bindings)

    @property
    def templates(self) -> EnvironmentsTemplates:
        return EnvironmentsTemplates(self._client, self._bindings)


class EnvironmentsEnvironmentId(Resource):
    async def delete(self, *, if_match: str) -> wire.EnvironmentView:
        from .api.environments import delete_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.EnvironmentView:
        from .api.environments import get_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def desktop_viewer(self, *, body: wire.OpenViewer) -> wire.DesktopViewer:
        from .api.environments import open_desktop_viewer as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def retry_creation(self, *, if_match: str) -> wire.EnvironmentView:
        from .api.environments import retry_environment_creation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def start(self, *, if_match: str) -> wire.EnvironmentView:
        from .api.environments import start_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def stop(self, *, if_match: str) -> wire.EnvironmentView:
        from .api.environments import stop_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.EnvironmentUpdate, if_match: str) -> wire.EnvironmentView:
        from .api.environments import update_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def files(self) -> EnvironmentsEnvironmentIdFiles:
        return EnvironmentsEnvironmentIdFiles(self._client, self._bindings)

    @property
    def computer(self) -> EnvironmentsEnvironmentIdComputer:
        return EnvironmentsEnvironmentIdComputer(self._client, self._bindings)

    @property
    def metrics(self) -> EnvironmentsEnvironmentIdMetrics:
        return EnvironmentsEnvironmentIdMetrics(self._client, self._bindings)

    @property
    def desktop_control(self) -> EnvironmentsEnvironmentIdDesktopControl:
        return EnvironmentsEnvironmentIdDesktopControl(self._client, self._bindings)

    @property
    def creation(self) -> EnvironmentsEnvironmentIdCreation:
        return EnvironmentsEnvironmentIdCreation(self._client, self._bindings)

    @property
    def desktop_preview(self) -> EnvironmentsEnvironmentIdDesktopPreview:
        return EnvironmentsEnvironmentIdDesktopPreview(self._client, self._bindings)

    @property
    def kubernetes(self) -> EnvironmentsEnvironmentIdKubernetes:
        return EnvironmentsEnvironmentIdKubernetes(self._client, self._bindings)

    @property
    def credential_sessions(self) -> EnvironmentsEnvironmentIdCredentialSessions:
        return EnvironmentsEnvironmentIdCredentialSessions(self._client, self._bindings)

    @property
    def metrics_binding(self) -> EnvironmentsEnvironmentIdMetricsBinding:
        return EnvironmentsEnvironmentIdMetricsBinding(self._client, self._bindings)

    @property
    def debug_hold(self) -> EnvironmentsEnvironmentIdDebugHold:
        return EnvironmentsEnvironmentIdDebugHold(self._client, self._bindings)


class EnvironmentsEnvironmentIdFiles(Resource):
    async def access(
        self, *, body: wire.Browse | wire.Locate | wire.Read | wire.Write
    ) -> wire.Directory | wire.Document | wire.FileLocation:
        from .api.environments import access_instance_files as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class Threads(Resource):
    async def create(self, *, body: wire.NewThread, idempotency_key: str) -> wire.SubmissionReceipt:
        from .api.runs import create_thread as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        q: str | Omit | None = OMIT,
        event_target: bool | Omit = OMIT,
        session_id: str | Omit | None = OMIT,
        occurrence_id: str | Omit | None = OMIT,
        origin: builtins.list[wire.ListThreadsOriginType0Item] | Omit | None = OMIT,
        origin_run_id: str | Omit | None = OMIT,
        text_query: str | Omit | None = OMIT,
        label: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.ThreadPage | wire.ThreadSummaryPage, wire.Thread | wire.ThreadSummary]:
        from .api.runs import list_threads as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        view=view,
                        q=q,
                        event_target=event_target,
                        session_id=session_id,
                        occurrence_id=occurrence_id,
                        origin=origin,
                        origin_run_id=origin_run_id,
                        text_query=text_query,
                        label=label,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, thread_id: str) -> ThreadsThreadId:
        return ThreadsThreadId(self._client, self._bind("thread_id", thread_id))


class ThreadsThreadId(Resource):
    async def archive(self, *, if_match: str) -> wire.Thread:
        from .api.runs import archive_thread as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.ThreadDetail:
        from .api.runs import get_thread as endpoint

        return (
            await self._client._request(
                endpoint.build_request(thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def stream(
        self,
        *,
        run: str | Omit | None = OMIT,
        position: str | Omit | None = OMIT,
        last_event_id: str | Omit | None = OMIT,
    ) -> ThreadStream:
        from ..streaming import ThreadStream
        from .api.runs import thread_stream as endpoint

        return ThreadStream(
            self,
            endpoint.build_request(
                run=run, position=position, last_event_id=last_event_id, thread_id=self._bindings["thread_id"]
            ),
        )

    async def update(self, *, body: wire.ThreadUpdate, if_match: str) -> wire.Thread:
        from .api.runs import update_thread as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def environments(self) -> ThreadsThreadIdEnvironments:
        return ThreadsThreadIdEnvironments(self._client, self._bindings)

    @property
    def memories(self) -> ThreadsThreadIdMemories:
        return ThreadsThreadIdMemories(self._client, self._bindings)

    @property
    def tool_executions(self) -> ThreadsThreadIdToolExecutions:
        return ThreadsThreadIdToolExecutions(self._client, self._bindings)

    @property
    def inbox(self) -> ThreadsThreadIdInbox:
        return ThreadsThreadIdInbox(self._client, self._bindings)

    @property
    def browsers(self) -> ThreadsThreadIdBrowsers:
        return ThreadsThreadIdBrowsers(self._client, self._bindings)

    @property
    def session_bindings(self) -> ThreadsThreadIdSessionBindings:
        return ThreadsThreadIdSessionBindings(self._client, self._bindings)

    @property
    def runs(self) -> ThreadsThreadIdRuns:
        return ThreadsThreadIdRuns(self._client, self._bindings)


class ThreadsThreadIdEnvironments(Resource):
    async def create(self, *, body: wire.MountCreate, if_match: str) -> wire.MountView:
        from .api.environments import add_environment_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def list(self) -> wire.MountPage:
        from .api.environments import list_environment_mounts as endpoint

        return (
            await self._client._request(
                endpoint.build_request(thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, mount_name: str) -> ThreadsThreadIdEnvironmentsMountName:
        return ThreadsThreadIdEnvironmentsMountName(self._client, self._bind("mount_name", mount_name))


class ThreadsThreadIdEnvironmentsMountName(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.environments import remove_environment_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, mount_name=self._bindings["mount_name"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.MountUpdate, if_match: str) -> wire.MountView:
        from .api.environments import update_environment_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    if_match=if_match,
                    mount_name=self._bindings["mount_name"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def files(self) -> ThreadsThreadIdEnvironmentsMountNameFiles:
        return ThreadsThreadIdEnvironmentsMountNameFiles(self._client, self._bindings)


class ThreadsThreadIdEnvironmentsMountNameFiles(Resource):
    async def access(
        self, *, body: wire.Browse | wire.Locate | wire.Read | wire.Write
    ) -> wire.Directory | wire.Document | wire.FileLocation:
        from .api.environments import access_mounted_files as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, mount_name=self._bindings["mount_name"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ThreadsThreadIdMemories(Resource):
    async def create(self, *, body: wire.MemoryMount, if_match: str) -> wire.MemoryMount:
        from .api.memories import add_memory_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def list(self) -> wire.MemoryMountPage:
        from .api.memories import list_memory_mounts as endpoint

        return (
            await self._client._request(
                endpoint.build_request(thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, name: str) -> ThreadsThreadIdMemoriesName:
        return ThreadsThreadIdMemoriesName(self._client, self._bind("name", name))


class Memories(Resource):
    async def create(self, *, body: wire.MemoryCreate) -> wire.Memory:
        from .api.memories import create_memory as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        kind: wire.MemoryKind | Omit | None = OMIT,
        type_: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.MemoryPage, wire.Memory]:
        from .api.memories import list_memories as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(label=label, kind=kind, type_=type_, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, memory_id: str) -> MemoriesMemoryId:
        return MemoriesMemoryId(self._client, self._bind("memory_id", memory_id))

    @property
    def organizations(self) -> MemoriesOrganizations:
        return MemoriesOrganizations(self._client, self._bindings)

    @property
    def spaces(self) -> MemoriesSpaces:
        return MemoriesSpaces(self._client, self._bindings)

    @property
    def guidance_presets(self) -> MemoriesGuidancePresets:
        return MemoriesGuidancePresets(self._client, self._bindings)


class MemoriesMemoryId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.memories import delete_memory as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Memory:
        from .api.memories import get_memory as endpoint

        return (
            await self._client._request(
                endpoint.build_request(memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.MemoryUpdate, if_match: str) -> wire.Memory:
        from .api.memories import update_memory as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def records(self) -> MemoriesMemoryIdRecords:
        return MemoriesMemoryIdRecords(self._client, self._bindings)

    @property
    def files(self) -> MemoriesMemoryIdFiles:
        return MemoriesMemoryIdFiles(self._client, self._bindings)

    @property
    def organization(self) -> MemoriesMemoryIdOrganization:
        return MemoriesMemoryIdOrganization(self._client, self._bindings)

    @property
    def revisions(self) -> MemoriesMemoryIdRevisions:
        return MemoriesMemoryIdRevisions(self._client, self._bindings)


class MemoriesMemoryIdRecords(Resource):
    async def create(self, *, body: wire.MemoryRecordText) -> wire.MemoryRecordView:
        from .api.memories import add_record as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.MemoryRecordPage, wire.MemoryRecordView]:
        from .api.memories import list_records as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, memory_id=self._bindings["memory_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def search(self, *, body: wire.MemoryRecordSearch) -> wire.MemoryRecordPage:
        from .api.memories import search_records as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed

    def __call__(self, record_id: str) -> MemoriesMemoryIdRecordsRecordId:
        return MemoriesMemoryIdRecordsRecordId(self._client, self._bind("record_id", record_id))


class MemoriesOrganizations(Resource):
    async def create(self, *, body: wire.OrganizationRequest) -> wire.MemoryOrganization:
        from .api.memory_organizations import create_memory_organization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (202,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.MemoryOrganizationPage, wire.MemoryOrganization]:
        from .api.memory_organizations import list_memory_organizations as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, organization_id: str) -> MemoriesOrganizationsOrganizationId:
        return MemoriesOrganizationsOrganizationId(self._client, self._bind("organization_id", organization_id))


class MemoriesOrganizationsOrganizationId(Resource):
    async def get(self) -> wire.MemoryOrganization:
        from .api.memory_organizations import get_memory_organization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def candidate(self) -> MemoriesOrganizationsOrganizationIdCandidate:
        return MemoriesOrganizationsOrganizationIdCandidate(self._client, self._bindings)


class MemoriesOrganizationsOrganizationIdCandidate(Resource):
    async def apply(self, *, body: wire.CandidateApply) -> wire.OrganizationCandidate:
        from .api.memory_organizations import apply_organization_candidate as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def discard(self) -> wire.OrganizationCandidate:
        from .api.memory_organizations import discard_organization_candidate as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.OrganizationCandidate:
        from .api.memory_organizations import get_organization_candidate as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def diff(self) -> MemoriesOrganizationsOrganizationIdCandidateDiff:
        return MemoriesOrganizationsOrganizationIdCandidateDiff(self._client, self._bindings)

    @property
    def file(self) -> MemoriesOrganizationsOrganizationIdCandidateFile:
        return MemoriesOrganizationsOrganizationIdCandidateFile(self._client, self._bindings)

    @property
    def replacement(self) -> MemoriesOrganizationsOrganizationIdCandidateReplacement:
        return MemoriesOrganizationsOrganizationIdCandidateReplacement(self._client, self._bindings)


class EnvironmentsClients(Resource):
    async def connect(self, *, body: wire.ConnectionRequest) -> wire.Registered:
        from .api.client_environments import connect_client_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "none"
            )
        ).parsed

    async def create(self, *, body: wire.Registration) -> wire.Registered:
        from .api.client_environments import register_client_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "none"
            )
        ).parsed

    @property
    def pairings(self) -> EnvironmentsClientsPairings:
        return EnvironmentsClientsPairings(self._client, self._bindings)

    def __call__(self, environment_id: str) -> EnvironmentsClientsEnvironmentId:
        return EnvironmentsClientsEnvironmentId(self._client, self._bind("environment_id", environment_id))


class EnvironmentsClientsPairings(Resource):
    async def create(self) -> wire.PairingCreated:
        from .api.client_environments import create_client_pairing as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (201,), True, "none")
        ).parsed

    def __call__(self, pairing_id: str) -> EnvironmentsClientsPairingsPairingId:
        return EnvironmentsClientsPairingsPairingId(self._client, self._bind("pairing_id", pairing_id))


class EnvironmentsClientsPairingsPairingId(Resource):
    async def approve(self, *, body: wire.PairingApproval) -> wire.Pairing:
        from .api.client_environments import approve_client_pairing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def cancel(self) -> wire.Pairing:
        from .api.client_environments import cancel_client_pairing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(pairing_id=self._bindings["pairing_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def claim(self, *, body: wire.DeviceClaim, device_credential: str) -> wire.ClaimResult:
        from .api.client_environments import claim_client_pairing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
                device_credential=device_credential,
            )
        ).parsed

    async def get(self) -> wire.Pairing:
        from .api.client_environments import get_client_pairing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(pairing_id=self._bindings["pairing_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def recognize(self, *, body: wire.Recognition, device_credential: str) -> wire.Pairing:
        from .api.client_environments import recognize_client_pairing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
                device_credential=device_credential,
            )
        ).parsed


class Agents(Resource):
    async def create(self, *, body: wire.AgentCreate) -> wire.Agent:
        from .api.agents import create_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        archived: bool | Omit | None = OMIT,
        source: wire.AgentSource | Omit | None = OMIT,
        preset_kind: wire.PresetKind | Omit | None = OMIT,
        skill_id: str | Omit | None = OMIT,
        skill_revision_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.AgentPage, wire.Agent]:
        from .api.agents import list_agents as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        label=label,
                        q=q,
                        archived=archived,
                        source=source,
                        preset_kind=preset_kind,
                        skill_id=skill_id,
                        skill_revision_id=skill_revision_id,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def prepare_composer(self) -> wire.Agent:
        from .api.agents import prepare_composer as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "none")
        ).parsed

    async def validate(self, *, body: wire.AgentValidate) -> None:
        from .api.agents import validate_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), True, "safe_repeat_post"
            )
        ).parsed

    def __call__(self, agent_id: str) -> AgentsAgentId:
        return AgentsAgentId(self._client, self._bind("agent_id", agent_id))

    @property
    def toolsets(self) -> AgentsToolsets:
        return AgentsToolsets(self._client, self._bindings)

    @property
    def plugins(self) -> AgentsPlugins:
        return AgentsPlugins(self._client, self._bindings)


class AgentsAgentId(AgentMethods):
    async def archive(self, *, if_match: str) -> wire.Agent:
        from .api.agents import archive_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def duplicate(self, *, body: wire.AgentDuplicate) -> wire.Agent:
        from .api.agents import duplicate_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Agent:
        from .api.agents import get_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def unarchive(self, *, if_match: str) -> wire.Agent:
        from .api.agents import unarchive_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.AgentUpdate, if_match: str) -> wire.Agent:
        from .api.agents import update_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def revisions(self) -> AgentsAgentIdRevisions:
        return AgentsAgentIdRevisions(self._client, self._bindings)

    @property
    def avatar(self) -> AgentsAgentIdAvatar:
        return AgentsAgentIdAvatar(self._client, self._bindings)


class Schedules(Resource):
    async def create(self, *, body: wire.ScheduleCreate, idempotency_key: str) -> wire.Schedule:
        from .api.schedules import create_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    def list(
        self,
        *,
        limit: int | Omit = OMIT,
        app_id: str | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
        state: wire.ScheduleState | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        label: builtins.list[str] | Omit = OMIT,
        q: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SchedulePage, wire.Schedule]:
        from .api.schedules import list_schedules as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        app_id=app_id,
                        cursor=next_cursor,
                        state=state,
                        agent_id=agent_id,
                        principal_id=principal_id,
                        label=label,
                        q=q,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, schedule_id: str) -> SchedulesScheduleId:
        return SchedulesScheduleId(self._client, self._bind("schedule_id", schedule_id))

    @property
    def preview(self) -> SchedulesPreview:
        return SchedulesPreview(self._client, self._bindings)


class SchedulesScheduleId(Resource):
    async def archive(self, *, if_match: str) -> wire.Schedule:
        from .api.schedules import archive_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def dispatch(self, *, body: wire.ScheduleCommand, idempotency_key: str, if_match: str) -> wire.Occurrence:
        from .api.schedules import dispatch_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    idempotency_key=idempotency_key,
                    if_match=if_match,
                    schedule_id=self._bindings["schedule_id"],
                ),
                endpoint._parse_response,
                (200, 202),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    async def duplicate(self, *, body: wire.ScheduleDuplicate) -> wire.Schedule:
        from .api.schedules import duplicate_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def enable(self, *, body: wire.ScheduleCommand, if_match: str) -> wire.Schedule:
        from .api.schedules import enable_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Schedule:
        from .api.schedules import get_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def pause(self, *, body: wire.ScheduleCommand, if_match: str) -> wire.Schedule:
        from .api.schedules import pause_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ScheduleUpdate, if_match: str) -> wire.Schedule:
        from .api.schedules import update_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def occurrences(self) -> SchedulesScheduleIdOccurrences:
        return SchedulesScheduleIdOccurrences(self._client, self._bindings)

    @property
    def status(self) -> SchedulesScheduleIdStatus:
        return SchedulesScheduleIdStatus(self._client, self._bindings)


class Skills(Resource):
    async def create(self, *, body: wire.SkillCreate) -> wire.Skill:
        from .api.skills import create_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        source: wire.ListSkillsSourceType0 | Omit | None = OMIT,
        archived: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SkillPage, wire.Skill]:
        from .api.skills import list_skills as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        label=label, q=q, source=source, archived=archived, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def validate(self, *, body: wire.SkillValidate) -> wire.SkillManifest:
        from .api.skills import validate_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
            )
        ).parsed

    def __call__(self, skill_id: str) -> SkillsSkillId:
        return SkillsSkillId(self._client, self._bind("skill_id", skill_id))

    @property
    def builtin(self) -> SkillsBuiltin:
        return SkillsBuiltin(self._client, self._bindings)


class SkillsSkillId(Resource):
    async def archive(self, *, if_match: str) -> wire.Skill:
        from .api.skills import archive_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def duplicate(self, *, body: wire.SkillDuplicate) -> wire.Skill:
        from .api.skills import duplicate_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Skill:
        from .api.skills import get_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def unarchive(self, *, if_match: str) -> wire.Skill:
        from .api.skills import unarchive_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.SkillUpdate, if_match: str) -> wire.Skill:
        from .api.skills import update_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def revisions(self) -> SkillsSkillIdRevisions:
        return SkillsSkillIdRevisions(self._client, self._bindings)


class Workspaces(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.WorkspacePage, wire.Workspace]:
        from .api.tenancy import list_workspaces as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, workspace_id: str) -> WorkspacesWorkspaceId:
        return WorkspacesWorkspaceId(self._client, self._bind("workspace_id", workspace_id))


class WorkspacesWorkspaceId(Resource):
    async def archive(self, *, if_match: str) -> wire.Workspace:
        from .api.tenancy import archive_workspace as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Workspace:
        from .api.tenancy import get_workspace as endpoint

        return (
            await self._client._request(
                endpoint.build_request(workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.WorkspaceUpdate, if_match: str) -> wire.Workspace:
        from .api.tenancy import update_workspace as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    @property
    def grants(self) -> WorkspacesWorkspaceIdGrants:
        return WorkspacesWorkspaceIdGrants(self._client, self._bindings)

    @property
    def service_accounts(self) -> WorkspacesWorkspaceIdServiceAccounts:
        return WorkspacesWorkspaceIdServiceAccounts(self._client, self._bindings)

    @property
    def invitations(self) -> WorkspacesWorkspaceIdInvitations:
        return WorkspacesWorkspaceIdInvitations(self._client, self._bindings)

    @property
    def invite_links(self) -> WorkspacesWorkspaceIdInviteLinks:
        return WorkspacesWorkspaceIdInviteLinks(self._client, self._bindings)

    @property
    def icon(self) -> WorkspacesWorkspaceIdIcon:
        return WorkspacesWorkspaceIdIcon(self._client, self._bindings)

    @property
    def audit_events(self) -> WorkspacesWorkspaceIdAuditEvents:
        return WorkspacesWorkspaceIdAuditEvents(self._client, self._bindings)

    @property
    def keys(self) -> WorkspacesWorkspaceIdKeys:
        return WorkspacesWorkspaceIdKeys(self._client, self._bindings)


class Browsers(Resource):
    async def attach(self, *, body: wire.BrowserAttach) -> wire.Browser:
        from .api.browsers import attach_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    async def create(self, *, body: wire.BrowserCreate) -> wire.Browser:
        from .api.browsers import create_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, app_id: str | Omit | None = OMIT
    ) -> CursorPage[wire.BrowserPage, wire.Browser]:
        from .api.browsers import list_browsers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, app_id=app_id),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, browser_id: str) -> BrowsersBrowserId:
        return BrowsersBrowserId(self._client, self._bind("browser_id", browser_id))


class AuthConfiguration(Resource):
    async def get(self) -> wire.AuthConfiguration:
        from .api.auth import auth_configuration as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed


class Connections(Resource):
    async def create(self, *, body: wire.ConnectionCreate) -> wire.Connection:
        from .api.connections import create_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        archive_view: wire.ListConnectionsArchiveView | Omit = OMIT,
    ) -> CursorPage[wire.ConnectionPage, wire.Connection]:
        from .api.connections import list_connections as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, archive_view=archive_view),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, connection_id: str) -> ConnectionsConnectionId:
        return ConnectionsConnectionId(self._client, self._bind("connection_id", connection_id))

    @property
    def callback(self) -> ConnectionsCallback:
        return ConnectionsCallback(self._client, self._bindings)

    @property
    def redirect_uri(self) -> ConnectionsRedirectUri:
        return ConnectionsRedirectUri(self._client, self._bindings)

    @property
    def mcp_servers(self) -> ConnectionsMcpServers:
        return ConnectionsMcpServers(self._client, self._bindings)


class ConnectionsConnectionId(Resource):
    async def authorize(self, *, body: wire.AuthorizationRequest, if_match: str) -> wire.AuthorizationResult:
        from .api.connections import authorize_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Connection:
        from .api.connections import get_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def revoke(self, *, if_match: str) -> wire.RevokedConnection:
        from .api.connections import revoke_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def test(self) -> wire.ConnectionTest:
        from .api.connections import test_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ConnectionUpdate, if_match: str) -> wire.Connection:
        from .api.connections import update_connection as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def tools(self) -> ConnectionsConnectionIdTools:
        return ConnectionsConnectionIdTools(self._client, self._bindings)


class Providers(Resource):
    @property
    def models(self) -> ProvidersModels:
        return ProvidersModels(self._client, self._bindings)

    @property
    def cloudflare_deployments(self) -> ProvidersCloudflareDeployments:
        return ProvidersCloudflareDeployments(self._client, self._bindings)

    @property
    def connectors(self) -> ProvidersConnectors:
        return ProvidersConnectors(self._client, self._bindings)

    @property
    def browsers(self) -> ProvidersBrowsers:
        return ProvidersBrowsers(self._client, self._bindings)

    @property
    def environments(self) -> ProvidersEnvironments:
        return ProvidersEnvironments(self._client, self._bindings)

    @property
    def memories(self) -> ProvidersMemories:
        return ProvidersMemories(self._client, self._bindings)

    @property
    def web(self) -> ProvidersWeb:
        return ProvidersWeb(self._client, self._bindings)

    @property
    def types(self) -> ProvidersTypes:
        return ProvidersTypes(self._client, self._bindings)


class ProvidersModels(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_model_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_model_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, provider_id: str) -> ProvidersModelsProviderId:
        return ProvidersModelsProviderId(self._client, self._bind("provider_id", provider_id))


class ProvidersModelsProviderId(Resource):
    async def authorize(self, *, body: wire.ProviderAuthorizationRequest) -> wire.AuthorizationStart:
        from .api.providers import authorize_model as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_model_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_model_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def catalog_pricing(self, *, model_name: str, model_api: str | Omit | None = OMIT) -> wire.ModelPricing:
        from .api.models import preview_model_catalog_pricing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    model_name=model_name, model_api=model_api, provider_id=self._bindings["provider_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_model_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_model_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def authorization(self) -> ProvidersModelsProviderIdAuthorization:
        return ProvidersModelsProviderIdAuthorization(self._client, self._bindings)

    @property
    def models(self) -> ProvidersModelsProviderIdModels:
        return ProvidersModelsProviderIdModels(self._client, self._bindings)


class BrowsersBrowserId(Resource):
    async def viewer(self) -> wire.BrowserViewer:
        from .api.browsers import browser_viewer as endpoint

        return (
            await self._client._request(
                endpoint.build_request(browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def change_geometry(self, *, body: wire.GeometryChange) -> wire.GeometryResult:
        from .api.browsers import change_browser_geometry as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Browser:
        from .api.browsers import get_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def handback(self, *, if_match: str) -> wire.Browser:
        from .api.browsers import handback_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def prepare(self) -> wire.Browser:
        from .api.browsers import prepare_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def release(self, *, if_match: str) -> wire.Browser:
        from .api.browsers import release_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def renew(self, *, body: wire.RenewControl) -> wire.Browser:
        from .api.browsers import renew_browser_control as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def stop(self, *, if_match: str) -> wire.Browser:
        from .api.browsers import stop_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def takeover(self, *, body: wire.BrowserTakeover | Omit | None = OMIT, if_match: str) -> wire.Browser:
        from .api.browsers import takeover_browser as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, browser_id=self._bindings["browser_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class Runs(Resource):
    def list(
        self,
        *,
        text_query: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        status: wire.ListRunsStatusType0 | Omit | None = OMIT,
        created_after: datetime.datetime | Omit | None = OMIT,
        created_before: datetime.datetime | Omit | None = OMIT,
        sealed_after: datetime.datetime | Omit | None = OMIT,
        sealed_before: datetime.datetime | Omit | None = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.RunPage, wire.RunListItem]:
        from .api.runs import list_runs as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        text_query=text_query,
                        agent_id=agent_id,
                        session_id=session_id,
                        thread_id=thread_id,
                        principal_id=principal_id,
                        status=status,
                        created_after=created_after,
                        created_before=created_before,
                        sealed_after=sealed_after,
                        sealed_before=sealed_before,
                        agent_revision_id=agent_revision_id,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def summarize(
        self,
        *,
        sealed_after: datetime.datetime,
        sealed_before: datetime.datetime | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        session_ids: builtins.list[str] | Omit = OMIT,
    ) -> wire.RunSummary:
        from .api.runs import summarize_runs as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    sealed_after=sealed_after,
                    sealed_before=sealed_before,
                    agent_id=agent_id,
                    agent_revision_id=agent_revision_id,
                    session_ids=session_ids,
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, run_id: str) -> RunsRunId:
        return RunsRunId(self._client, self._bind("run_id", run_id))


class RunsRunId(RunMethods):
    async def cancel(self) -> wire.Run:
        from .api.runs import cancel_run as endpoint

        return (
            await self._client._request(
                endpoint.build_request(run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed

    async def fork(self, *, body: wire.Fork, idempotency_key: str) -> wire.SubmissionReceipt:
        from .api.runs import fork_run as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key, run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    async def get(
        self,
        *,
        view: wire.ReadView | Omit = wire.ReadView.DETAILED,
        section: wire.GetRunSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.Run | wire.RunCompact | wire.TextRead:
        from .api.runs import get_run as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    run_id=self._bindings["run_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def _resume_wire(self, *, body: wire.Resume, idempotency_key: str) -> wire.Run:
        from .api.runs import resume_run as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key, run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    async def update(self, *, body: wire.RunLabels, if_match: str) -> wire.Run:
        from .api.runs import update_run as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def apps(self) -> RunsRunIdApps:
        return RunsRunIdApps(self._client, self._bindings)

    @property
    def agent(self) -> RunsRunIdAgent:
        return RunsRunIdAgent(self._client, self._bindings)

    @property
    def attempts(self) -> RunsRunIdAttempts:
        return RunsRunIdAttempts(self._client, self._bindings)

    @property
    def contents(self) -> RunsRunIdContents:
        return RunsRunIdContents(self._client, self._bindings)

    @property
    def lineage(self) -> RunsRunIdLineage:
        return RunsRunIdLineage(self._client, self._bindings)

    @property
    def mcp_inputs(self) -> RunsRunIdMcpInputs:
        return RunsRunIdMcpInputs(self._client, self._bindings)

    @property
    def items(self) -> RunsRunIdItems:
        return RunsRunIdItems(self._client, self._bindings)

    @property
    def images(self) -> RunsRunIdImages:
        return RunsRunIdImages(self._client, self._bindings)


class RunsRunIdApps(Resource):
    def __call__(self, app_id: str) -> RunsRunIdAppsAppId:
        return RunsRunIdAppsAppId(self._client, self._bind("app_id", app_id))


class RunsRunIdAppsAppId(Resource):
    @property
    def tools(self) -> RunsRunIdAppsAppIdTools:
        return RunsRunIdAppsAppIdTools(self._client, self._bindings)

    @property
    def open(self) -> RunsRunIdAppsAppIdOpen:
        return RunsRunIdAppsAppIdOpen(self._client, self._bindings)

    @property
    def resources(self) -> RunsRunIdAppsAppIdResources:
        return RunsRunIdAppsAppIdResources(self._client, self._bindings)


class RunsRunIdAppsAppIdTools(Resource):
    async def call(self, *, body: wire.AppToolCall) -> wire.AppToolResult:
        from .api.runs import call_run_app_tool as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersCloudflareDeployments(Resource):
    async def create(self, *, body: wire.DeploymentCreate) -> wire.Deployment:
        from .api.cloudflare_deployments import create_cloudflare_deployment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (202,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.DeploymentList, wire.Deployment]:
        from .api.cloudflare_deployments import list_cloudflare_deployments as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, deployment_id: str) -> ProvidersCloudflareDeploymentsDeploymentId:
        return ProvidersCloudflareDeploymentsDeploymentId(self._client, self._bind("deployment_id", deployment_id))


class ProvidersCloudflareDeploymentsDeploymentId(Resource):
    async def cancel_upgrade(self, *, if_match: str) -> wire.Deployment:
        from .api.cloudflare_deployments import cancel_cloudflare_deployment_upgrade as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, deployment_id=self._bindings["deployment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Deployment:
        from .api.cloudflare_deployments import get_cloudflare_deployment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(deployment_id=self._bindings["deployment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def retire(self, *, if_match: str) -> wire.Deployment:
        from .api.cloudflare_deployments import retire_cloudflare_deployment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, deployment_id=self._bindings["deployment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def retry(self, *, body: wire.DeploymentRetry, if_match: str) -> wire.Deployment:
        from .api.cloudflare_deployments import retry_cloudflare_deployment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, deployment_id=self._bindings["deployment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def upgrade(self, *, body: wire.DeploymentUpgrade, if_match: str) -> wire.Deployment:
        from .api.cloudflare_deployments import upgrade_cloudflare_deployment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, deployment_id=self._bindings["deployment_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed


class ThreadsThreadIdToolExecutions(Resource):
    def list(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        active: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        kind: wire.ExecutionKind | Omit | Literal["external", "mcp_task", "shell"] | None = OMIT,
    ) -> CursorPage[wire.ExecutionPage, wire.ExecutionView]:
        from .api.runs import list_tool_executions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        run_id=run_id,
                        active=active,
                        limit=limit,
                        cursor=next_cursor,
                        kind=wire.ExecutionKind(kind) if isinstance(kind, str) else kind,
                        thread_id=self._bindings["thread_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, execution_id: str) -> ThreadsThreadIdToolExecutionsExecutionId:
        return ThreadsThreadIdToolExecutionsExecutionId(self._client, self._bind("execution_id", execution_id))


class ThreadsThreadIdToolExecutionsExecutionId(ExecutionMethods):
    async def cancel(self) -> wire.ExecutionView:
        from .api.runs import cancel_tool_execution as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (202,),
                True,
                "safe_repeat_post",
            )
        ).parsed

    async def get(self) -> wire.ExecutionView:
        from .api.runs import get_tool_execution as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def result(
        self, *, offset: int | Omit = OMIT, limit: int | Omit = OMIT, version: str | Omit | None = OMIT
    ) -> wire.TextRead:
        from .api.runs import get_tool_execution_result as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    offset=offset,
                    limit=limit,
                    version=version,
                    execution_id=self._bindings["execution_id"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def observation(self) -> wire.ExecutionObservation:
        from .api.runs import observe_tool_execution as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def respond(self, *, body: wire.FailedResponse | wire.SuccessfulResponse) -> wire.ExecutionView:
        from .api.runs import respond_to_tool_execution as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed


class EnvironmentsClientsEnvironmentId(Resource):
    async def get(self) -> wire.ClientEnvironment:
        from .api.client_environments import get_client_environment as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def revoke_credential(self, *, if_match: str) -> wire.Registered:
        from .api.client_environments import revoke_client_environment_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def rotate_credential(self, *, if_match: str) -> wire.Registered:
        from .api.client_environments import rotate_client_environment_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def status(self) -> EnvironmentsClientsEnvironmentIdStatus:
        return EnvironmentsClientsEnvironmentIdStatus(self._client, self._bindings)


class EnvironmentsClientsEnvironmentIdStatus(Resource):
    async def update(self, *, body: wire.StatusChange, if_match: str) -> wire.ClientEnvironment:
        from .api.client_environments import change_client_environment_status as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class Organizations(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.OrganizationPage, wire.Organization]:
        from .api.tenancy import list_organizations as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, organization_id: str) -> OrganizationsOrganizationId:
        return OrganizationsOrganizationId(self._client, self._bind("organization_id", organization_id))


class OrganizationsOrganizationId(Resource):
    async def get(self) -> wire.Organization:
        from .api.tenancy import get_organization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.OrganizationUpdate, if_match: str) -> wire.Organization:
        from .api.tenancy import update_organization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    @property
    def grants(self) -> OrganizationsOrganizationIdGrants:
        return OrganizationsOrganizationIdGrants(self._client, self._bindings)

    @property
    def invitations(self) -> OrganizationsOrganizationIdInvitations:
        return OrganizationsOrganizationIdInvitations(self._client, self._bindings)

    @property
    def invite_links(self) -> OrganizationsOrganizationIdInviteLinks:
        return OrganizationsOrganizationIdInviteLinks(self._client, self._bindings)

    @property
    def workspaces(self) -> OrganizationsOrganizationIdWorkspaces:
        return OrganizationsOrganizationIdWorkspaces(self._client, self._bindings)

    @property
    def icon(self) -> OrganizationsOrganizationIdIcon:
        return OrganizationsOrganizationIdIcon(self._client, self._bindings)

    @property
    def update_notices(self) -> OrganizationsOrganizationIdUpdateNotices:
        return OrganizationsOrganizationIdUpdateNotices(self._client, self._bindings)

    @property
    def app_plugins(self) -> OrganizationsOrganizationIdAppPlugins:
        return OrganizationsOrganizationIdAppPlugins(self._client, self._bindings)

    @property
    def members(self) -> OrganizationsOrganizationIdMembers:
        return OrganizationsOrganizationIdMembers(self._client, self._bindings)

    @property
    def audit_events(self) -> OrganizationsOrganizationIdAuditEvents:
        return OrganizationsOrganizationIdAuditEvents(self._client, self._bindings)


class OrganizationsOrganizationIdGrants(Resource):
    async def create(self, *, body: wire.GrantCreate) -> wire.GrantView:
        from .api.tenancy import create_organization_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.GrantPage, wire.GrantView]:
        from .api.tenancy import list_organization_grants as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, grant_id: str) -> OrganizationsOrganizationIdGrantsGrantId:
        return OrganizationsOrganizationIdGrantsGrantId(self._client, self._bind("grant_id", grant_id))


class OrganizationsOrganizationIdGrantsGrantId(Resource):
    async def update(self, *, body: wire.GrantUpdate) -> wire.GrantView:
        from .api.tenancy import change_organization_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, grant_id=self._bindings["grant_id"], organization_id=self._bindings["organization_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def delete(self) -> None:
        from .api.tenancy import delete_organization_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    grant_id=self._bindings["grant_id"], organization_id=self._bindings["organization_id"]
                ),
                endpoint._parse_response,
                (204,),
                False,
                "none",
            )
        ).parsed


class Users(Resource):
    @property
    def me(self) -> UsersMe:
        return UsersMe(self._client, self._bindings)

    def __call__(self, user_id: str) -> UsersUserId:
        return UsersUserId(self._client, self._bind("user_id", user_id))


class UsersMe(Resource):
    async def password(self, *, body: wire.PasswordChange) -> None:
        from .api.tenancy import change_password as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
            )
        ).parsed

    async def disable(self, *, body: wire.AccountDisable) -> None:
        from .api.tenancy import disable_account as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
            )
        ).parsed

    async def get(self) -> wire.Profile:
        from .api.tenancy import get_profile as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed

    async def update(self, *, body: wire.ProfileUpdate, if_match: str) -> wire.Profile:
        from .api.tenancy import update_profile as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), False, "none"
            )
        ).parsed

    @property
    def keys(self) -> UsersMeKeys:
        return UsersMeKeys(self._client, self._bindings)

    @property
    def avatar(self) -> UsersMeAvatar:
        return UsersMeAvatar(self._client, self._bindings)

    @property
    def audit_events(self) -> UsersMeAuditEvents:
        return UsersMeAuditEvents(self._client, self._bindings)

    @property
    def login_sessions(self) -> UsersMeLoginSessions:
        return UsersMeLoginSessions(self._client, self._bindings)


class WorkspacesWorkspaceIdGrants(Resource):
    async def create(self, *, body: wire.GrantCreate) -> wire.GrantView:
        from .api.tenancy import create_workspace_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.GrantPage, wire.GrantView]:
        from .api.tenancy import list_workspace_grants as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, workspace_id=self._bindings["workspace_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, grant_id: str) -> WorkspacesWorkspaceIdGrantsGrantId:
        return WorkspacesWorkspaceIdGrantsGrantId(self._client, self._bind("grant_id", grant_id))


class WorkspacesWorkspaceIdGrantsGrantId(Resource):
    async def update(self, *, body: wire.GrantUpdate) -> wire.GrantView:
        from .api.tenancy import change_workspace_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, grant_id=self._bindings["grant_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def delete(self) -> None:
        from .api.tenancy import delete_workspace_grant as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    grant_id=self._bindings["grant_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (204,),
                False,
                "none",
            )
        ).parsed


class EnvironmentsEnvironmentIdComputer(Resource):
    async def check(self) -> wire.ComputerCheck:
        from .api.environments import check_computer as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class AgentsAgentIdRevisions(Resource):
    async def create(self, *, body: wire.AgentRevisionCreate, if_match: str) -> wire.AgentRevision:
        from .api.agents import create_agent_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200, 201),
                True,
                "none",
            )
        ).parsed

    def list(
        self, *, view: wire.ReadView | Omit = OMIT, limit: int | Omit | None = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.AgentRevisionPage | wire.RevisionSummaryPage, wire.AgentRevision | wire.RevisionSummary]:
        from .api.agents import list_agent_revisions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        view=view, limit=limit, cursor=next_cursor, agent_id=self._bindings["agent_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, revision_id: str) -> AgentsAgentIdRevisionsRevisionId:
        return AgentsAgentIdRevisionsRevisionId(self._client, self._bind("revision_id", revision_id))


class AgentsAgentIdRevisionsRevisionId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.ConfigSection | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.AgentRevision | wire.RevisionSummary | wire.TextRead:
        from .api.agents import get_agent_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    agent_id=self._bindings["agent_id"],
                    revision_id=self._bindings["revision_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def set_default(self, *, if_match: str) -> wire.Agent:
        from .api.agents import set_default_agent_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, agent_id=self._bindings["agent_id"], revision_id=self._bindings["revision_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def compare(self) -> AgentsAgentIdRevisionsRevisionIdCompare:
        return AgentsAgentIdRevisionsRevisionIdCompare(self._client, self._bindings)


class AgentsAgentIdRevisionsRevisionIdCompare(Resource):
    async def get(
        self,
        *,
        base_revision_id: str,
        section: wire.CompareAgentRevisionsSection | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.TextRead:
        from .api.agents import compare_agent_revisions as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    base_revision_id=base_revision_id,
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    agent_id=self._bindings["agent_id"],
                    revision_id=self._bindings["revision_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ConnectionsCallback(Resource):
    async def get(
        self,
        *,
        state: str,
        code: str | Omit | None = OMIT,
        error: str | Omit | None = OMIT,
        iss: str | Omit | None = OMIT,
        session_uri: str | Omit | None = OMIT,
    ) -> Any | wire.CallbackOutcome:
        from .api.connections import complete_authorization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(state=state, code=code, error=error, iss=iss, session_uri=session_uri),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class ProvidersModelsProviderIdAuthorization(Resource):
    async def delete(self) -> wire.AuthorizationDisconnect:
        from .api.providers import disconnect_model_authorization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.AuthorizationStatus:
        from .api.providers import model_authorization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def callback(self) -> ProvidersModelsProviderIdAuthorizationCallback:
        return ProvidersModelsProviderIdAuthorizationCallback(self._client, self._bindings)


class ProvidersModelsProviderIdAuthorizationCallback(Resource):
    async def create(self, *, body: wire.AuthorizationCallback) -> wire.AuthorizationStatus:
        from .api.providers import complete_model_authorization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersConnectors(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_connector_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_connector_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, provider_id: str) -> ProvidersConnectorsProviderId:
        return ProvidersConnectorsProviderId(self._client, self._bind("provider_id", provider_id))


class ProvidersConnectorsProviderId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_connector_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_connector_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_connector_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_connector_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def event_webhook(self) -> ProvidersConnectorsProviderIdEventWebhook:
        return ProvidersConnectorsProviderIdEventWebhook(self._client, self._bindings)

    @property
    def apps(self) -> ProvidersConnectorsProviderIdApps:
        return ProvidersConnectorsProviderIdApps(self._client, self._bindings)


class ProvidersConnectorsProviderIdEventWebhook(Resource):
    async def create(self, *, rotate: bool | Omit = OMIT, if_match: str) -> wire.Webhook:
        from .api.connector_events import configure_connector_event_webhook as endpoint

        return (
            await self._client._request(
                endpoint.build_request(rotate=rotate, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def delete(self, *, if_match: str) -> None:
        from .api.connector_events import delete_connector_event_webhook as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Webhook:
        from .api.connector_events import get_connector_event_webhook as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class Findings(Resource):
    async def create(self, *, body: wire.FindingCreate) -> wire.Finding:
        from .api.findings import create_finding as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "safe_repeat_post"
            )
        ).parsed

    def list(
        self,
        *,
        agent_id: str | Omit | None = OMIT,
        category: wire.Category | Omit | None = OMIT,
        severity: wire.Severity | Omit | None = OMIT,
        assessment: wire.Assessment | Omit | None = OMIT,
        closed: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.FindingPage, wire.Finding]:
        from .api.findings import list_findings as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        agent_id=agent_id,
                        category=category,
                        severity=severity,
                        assessment=assessment,
                        closed=closed,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def prepare_agent(self) -> wire.Agent:
        from .api.findings import prepare_finding_agent as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "none")
        ).parsed

    @property
    def automation(self) -> FindingsAutomation:
        return FindingsAutomation(self._client, self._bindings)

    def __call__(self, finding_id: str) -> FindingsFindingId:
        return FindingsFindingId(self._client, self._bind("finding_id", finding_id))

    @property
    def analyses(self) -> FindingsAnalyses:
        return FindingsAnalyses(self._client, self._bindings)


class FindingsAutomation(Resource):
    async def update(self, *, body: wire.AutomationPolicy, if_match: str) -> wire.AutomationConfig:
        from .api.findings import configure_finding_automation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), True, "none"
            )
        ).parsed

    async def get(self) -> wire.AutomationConfig:
        from .api.findings import get_finding_automation as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed

    async def run_now(self, *, idempotency_key: str) -> wire.AutomationDispatch:
        from .api.findings import run_finding_automation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200,),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    @property
    def status(self) -> FindingsAutomationStatus:
        return FindingsAutomationStatus(self._client, self._bindings)


class AuthEmailChange(Resource):
    async def confirm(self, *, body: wire.EmailChangeConfirm) -> None:
        from .api.auth import confirm_email_change as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
            )
        ).parsed


class AuthPasswordReset(Resource):
    async def confirm(self, *, body: wire.PasswordResetConfirm) -> None:
        from .api.auth import confirm_password_reset as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
            )
        ).parsed

    async def request(self, *, body: wire.PasswordReset) -> None:
        from .api.auth import request_password_reset as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
            )
        ).parsed


class Usage(Resource):
    async def get(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        ingested_after: datetime.datetime | Omit | None = OMIT,
        ingested_before: datetime.datetime | Omit | None = OMIT,
    ) -> wire.UsageSummary:
        from .api.usage import summarize_usage as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    run_id=run_id,
                    thread_id=thread_id,
                    session_id=session_id,
                    ingested_after=ingested_after,
                    ingested_before=ingested_before,
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def context(self) -> UsageContext:
        return UsageContext(self._client, self._bindings)

    @property
    def runs(self) -> UsageRuns:
        return UsageRuns(self._client, self._bindings)

    @property
    def sessions(self) -> UsageSessions:
        return UsageSessions(self._client, self._bindings)

    @property
    def members(self) -> UsageMembers:
        return UsageMembers(self._client, self._bindings)

    @property
    def records(self) -> UsageRecords:
        return UsageRecords(self._client, self._bindings)

    @property
    def agents(self) -> UsageAgents:
        return UsageAgents(self._client, self._bindings)

    @property
    def models(self) -> UsageModels:
        return UsageModels(self._client, self._bindings)

    @property
    def overview(self) -> UsageOverview:
        return UsageOverview(self._client, self._bindings)


class UsageContext(Resource):
    async def get(
        self,
        *,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        record_id: str | Omit | None = OMIT,
    ) -> wire.ContextUsage | None:
        from .api.usage import context_usage as endpoint

        return (
            await self._client._request(
                endpoint.build_request(thread_id=thread_id, run_id=run_id, record_id=record_id),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class Assets(AssetMethods):
    async def create(self, *, body: wire.AssetCreate) -> wire.Asset:
        from .api.assets import create_asset as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "safe_repeat_post"
            )
        ).parsed

    def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
        created_by_id: str | Omit | None = OMIT,
        source_kind: wire.ListAssetsSourceKindType0 | Omit | None = OMIT,
        status: wire.ListAssetsStatus | Omit = OMIT,
        order: wire.ListAssetsOrder | Omit = OMIT,
    ) -> CursorPage[wire.AssetPage, wire.ListedAsset]:
        from .api.assets import list_assets as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        cursor=next_cursor,
                        query=query,
                        created_by_id=created_by_id,
                        source_kind=source_kind,
                        status=status,
                        order=order,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    @property
    def uploads(self) -> AssetsUploads:
        return AssetsUploads(self._client, self._bindings)

    def __call__(self, asset_id: str) -> AssetsAssetId:
        return AssetsAssetId(self._client, self._bind("asset_id", asset_id))

    @property
    def storage(self) -> AssetsStorage:
        return AssetsStorage(self._client, self._bindings)


class ProvidersBrowsers(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_browser_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_browser_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, provider_id: str) -> ProvidersBrowsersProviderId:
        return ProvidersBrowsersProviderId(self._client, self._bind("provider_id", provider_id))


class Budgets(Resource):
    async def create(self, *, body: wire.BudgetCreate) -> wire.Budget:
        from .api.budgets import create_budget as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        scope: wire.BudgetScope | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.BudgetPage, wire.Budget]:
        from .api.budgets import list_budgets as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        scope=scope, agent_id=agent_id, principal_id=principal_id, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, budget_id: str) -> BudgetsBudgetId:
        return BudgetsBudgetId(self._client, self._bind("budget_id", budget_id))


class Connectors(Resource):
    @property
    def triggers(self) -> ConnectorsTriggers:
        return ConnectorsTriggers(self._client, self._bindings)

    @property
    def events(self) -> ConnectorsEvents:
        return ConnectorsEvents(self._client, self._bindings)


class ConnectorsTriggers(Resource):
    async def create(self, *, body: wire.TriggerCreate, idempotency_key: str) -> wire.ConnectorTrigger:
        from .api.connector_events import create_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    def list(
        self, *, connection_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.TriggerPage, wire.ConnectorTrigger]:
        from .api.connector_events import list_connector_triggers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(connection_id=connection_id, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, trigger_id: str) -> ConnectorsTriggersTriggerId:
        return ConnectorsTriggersTriggerId(self._client, self._bind("trigger_id", trigger_id))


class Metrics(Resource):
    @property
    def dashboards(self) -> MetricsDashboards:
        return MetricsDashboards(self._client, self._bindings)

    @property
    def devices(self) -> MetricsDevices:
        return MetricsDevices(self._client, self._bindings)

    @property
    def data_sources(self) -> MetricsDataSources:
        return MetricsDataSources(self._client, self._bindings)


class MetricsDashboards(Resource):
    async def create(self, *, body: wire.DashboardCreate) -> wire.Dashboard:
        from .api.metrics_dashboards import create_dashboard as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.DashboardPage, wire.Dashboard]:
        from .api.metrics_dashboards import list_dashboards as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, dashboard_id: str) -> MetricsDashboardsDashboardId:
        return MetricsDashboardsDashboardId(self._client, self._bind("dashboard_id", dashboard_id))

    @property
    def preset(self) -> MetricsDashboardsPreset:
        return MetricsDashboardsPreset(self._client, self._bindings)


class MetricsDevices(Resource):
    async def create(self, *, body: wire.DeviceCreate) -> wire.DeviceCredential:
        from .api.monitoring_devices import create_device as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.DevicePage, wire.Device]:
        from .api.monitoring_devices import list_devices as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, device_id: str) -> MetricsDevicesDeviceId:
        return MetricsDevicesDeviceId(self._client, self._bind("device_id", device_id))


class EnvironmentsEgressCredentials(Resource):
    async def create(self, *, body: wire.CredentialCreate) -> wire.Credential:
        from .api.egress_credentials import create_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, app_id: str | Omit | None = OMIT
    ) -> CursorPage[wire.CredentialPage, wire.Credential]:
        from .api.egress_credentials import list_egress_credentials as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, app_id=app_id),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, credential_id: str) -> EnvironmentsEgressCredentialsCredentialId:
        return EnvironmentsEgressCredentialsCredentialId(self._client, self._bind("credential_id", credential_id))


class ProvidersEnvironments(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_environment_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_environment_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def vercel_options(self, *, body: wire.VercelOptionsRequest) -> wire.VercelOptions:
        from .api.providers import vercel_provider_options as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
            )
        ).parsed

    def __call__(self, provider_id: str) -> ProvidersEnvironmentsProviderId:
        return ProvidersEnvironmentsProviderId(self._client, self._bind("provider_id", provider_id))


class EnvironmentsTemplates(Resource):
    async def create(self, *, body: wire.TemplateCreate) -> wire.Template:
        from .api.environments import create_environment_template as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.TemplatePage, wire.Template]:
        from .api.environments import list_environment_templates as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(label=label, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, template_id: str) -> EnvironmentsTemplatesTemplateId:
        return EnvironmentsTemplatesTemplateId(self._client, self._bind("template_id", template_id))


class MemoriesMemoryIdFiles(Resource):
    async def create(self, *, body: wire.MemoryFileCreate) -> wire.MemoryFile:
        from .api.memories import create_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    def list(
        self, *, prefix: str | Omit = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.MemoryFilePage, wire.MemoryFileEntry]:
        from .api.memories import list_files as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        prefix=prefix, limit=limit, cursor=next_cursor, memory_id=self._bindings["memory_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def move(self, *, body: wire.MemoryFileMove, if_match: str) -> wire.MemoryFile:
        from .api.memories import move_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    def __call__(self, path: str) -> MemoriesMemoryIdFilesPath:
        return MemoriesMemoryIdFilesPath(self._client, self._bind("path", path))


class ProvidersMemories(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_memory_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_memory_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, provider_id: str) -> ProvidersMemoriesProviderId:
        return ProvidersMemoriesProviderId(self._client, self._bind("provider_id", provider_id))


class MetricsDataSources(Resource):
    async def create(self, *, body: wire.DataSourceCreate) -> wire.DataSource:
        from .api.metrics_data_sources import create_metrics_data_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.DataSourcePage, wire.DataSource]:
        from .api.metrics_data_sources import list_metrics_data_sources as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, source_id: str) -> MetricsDataSourcesSourceId:
        return MetricsDataSourcesSourceId(self._client, self._bind("source_id", source_id))

    @property
    def capabilities(self) -> MetricsDataSourcesCapabilities:
        return MetricsDataSourcesCapabilities(self._client, self._bindings)

    @property
    def deployment_preset(self) -> MetricsDataSourcesDeploymentPreset:
        return MetricsDataSourcesDeploymentPreset(self._client, self._bindings)


class Models(Resource):
    async def create(self, *, body: wire.ModelCreate) -> wire.Model:
        from .api.models import create_model as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, include_pricing_status: bool | Omit = OMIT
    ) -> CursorPage[wire.ModelPage, wire.Model]:
        from .api.models import list_models as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, include_pricing_status=include_pricing_status
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, key: str) -> ModelsKey:
        return ModelsKey(self._client, self._bind("key", key))

    @property
    def media_defaults(self) -> ModelsMediaDefaults:
        return ModelsMediaDefaults(self._client, self._bindings)

    @property
    def catalog(self) -> ModelsCatalog:
        return ModelsCatalog(self._client, self._bindings)


class OrganizationsOrganizationIdInvitations(Resource):
    async def create(self, *, body: wire.InvitationCreate) -> wire.InvitationReceipt:
        from .api.tenancy import create_organization_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.InvitationPage, wire.Invitation]:
        from .api.tenancy import list_organization_invitations as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, invitation_id: str) -> OrganizationsOrganizationIdInvitationsInvitationId:
        return OrganizationsOrganizationIdInvitationsInvitationId(
            self._client, self._bind("invitation_id", invitation_id)
        )


class OrganizationsOrganizationIdInviteLinks(Resource):
    async def create(self, *, body: wire.InviteLinkCreate) -> wire.InviteLinkReceipt:
        from .api.tenancy import create_organization_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.InviteLinkPage, wire.InviteLink]:
        from .api.tenancy import list_organization_invite_links as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, link_id: str) -> OrganizationsOrganizationIdInviteLinksLinkId:
        return OrganizationsOrganizationIdInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class Realtime(RealtimeMethods):
    async def create_session(self, *, body: wire.RealtimeSessionCreate) -> wire.RealtimeSessionTicket:
        from .api.realtime import create_realtime_session as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    async def availability(
        self,
        *,
        agent_id: str,
        agent_revision_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        fork_run_id: str | Omit | None = OMIT,
        model: str | Omit | None = OMIT,
    ) -> wire.RealtimeAvailability:
        from .api.realtime import realtime_availability as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    agent_id=agent_id,
                    agent_revision_id=agent_revision_id,
                    thread_id=thread_id,
                    fork_run_id=fork_run_id,
                    model=model,
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class SecretStores(Resource):
    async def create(self, *, body: wire.SecretStoreCreate) -> wire.SecretStore:
        from .api.secret_stores import create_secret_store as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    async def list_types(self) -> builtins.list[wire.SecretStoreType]:
        from .api.secret_stores import list_secret_store_types as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SecretStorePage, wire.SecretStore]:
        from .api.secret_stores import list_secret_stores as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, store_id: str) -> SecretStoresStoreId:
        return SecretStoresStoreId(self._client, self._bind("store_id", store_id))


class WorkspacesWorkspaceIdServiceAccounts(Resource):
    async def create(self, *, body: wire.ServiceAccountCreate) -> wire.ServiceAccount:
        from .api.tenancy import create_service_account as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ServiceAccountPage, wire.ServiceAccount]:
        from .api.tenancy import list_service_accounts as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, workspace_id=self._bindings["workspace_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, account_id: str) -> WorkspacesWorkspaceIdServiceAccountsAccountId:
        return WorkspacesWorkspaceIdServiceAccountsAccountId(self._client, self._bind("account_id", account_id))


class WorkspacesWorkspaceIdServiceAccountsAccountId(Resource):
    async def delete(self, *, if_match: str) -> wire.ServiceAccount:
        from .api.tenancy import delete_service_account as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    account_id=self._bindings["account_id"],
                    workspace_id=self._bindings["workspace_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def get(self) -> wire.ServiceAccount:
        from .api.tenancy import get_service_account as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    account_id=self._bindings["account_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.ServiceAccountUpdate, if_match: str) -> wire.ServiceAccount:
        from .api.tenancy import update_service_account as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    if_match=if_match,
                    account_id=self._bindings["account_id"],
                    workspace_id=self._bindings["workspace_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    @property
    def keys(self) -> WorkspacesWorkspaceIdServiceAccountsAccountIdKeys:
        return WorkspacesWorkspaceIdServiceAccountsAccountIdKeys(self._client, self._bindings)

    @property
    def connections(self) -> WorkspacesWorkspaceIdServiceAccountsAccountIdConnections:
        return WorkspacesWorkspaceIdServiceAccountsAccountIdConnections(self._client, self._bindings)


class WorkspacesWorkspaceIdServiceAccountsAccountIdKeys(Resource):
    async def create(self, *, body: wire.KeyCreate) -> wire.IssuedKey:
        from .api.tenancy import create_service_account_key as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, account_id=self._bindings["account_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ApiKeyPage, wire.ApiKey]:
        from .api.tenancy import list_service_account_keys as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        cursor=next_cursor,
                        account_id=self._bindings["account_id"],
                        workspace_id=self._bindings["workspace_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class Sessions(Resource):
    async def create(self, *, body: wire.SessionCreate) -> wire.Session:
        from .api.runs import create_session as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        title: str | Omit | None = OMIT,
        event_target: bool | Omit = OMIT,
        text_query: str | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        application: str | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        status: builtins.list[wire.RunStatus] | Omit = OMIT,
        trigger: builtins.list[wire.Trigger] | Omit = OMIT,
        updated_after: datetime.datetime | Omit | None = OMIT,
        updated_before: datetime.datetime | Omit | None = OMIT,
        label: builtins.list[str] | Omit = OMIT,
        sort: wire.ListSessionsSort | Omit = OMIT,
        direction: wire.ListSessionsDirection | Omit = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SessionPage | wire.SessionSummaryPage, wire.Session | wire.SessionSummary]:
        from .api.runs import list_sessions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        view=view,
                        title=title,
                        event_target=event_target,
                        text_query=text_query,
                        q=q,
                        application=application,
                        app_id=app_id,
                        agent_id=agent_id,
                        status=status,
                        trigger=trigger,
                        updated_after=updated_after,
                        updated_before=updated_before,
                        label=label,
                        sort=sort,
                        direction=direction,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, session_id: str) -> SessionsSessionId:
        return SessionsSessionId(self._client, self._bind("session_id", session_id))


class SkillsSkillIdRevisions(Resource):
    async def create(self, *, body: wire.SkillRevisionCreate, if_match: str) -> wire.SkillRevision:
        from .api.skills import create_skill_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200, 201),
                True,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SkillRevisionPage, wire.SkillRevision]:
        from .api.skills import list_skill_revisions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, skill_id=self._bindings["skill_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, revision_id: str) -> SkillsSkillIdRevisionsRevisionId:
        return SkillsSkillIdRevisionsRevisionId(self._client, self._bind("revision_id", revision_id))


class MemoriesSpaces(Resource):
    async def create(self, *, body: wire.MemorySpaceCreate) -> wire.MemorySpace:
        from .api.memory_spaces import create_space as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        enabled: bool | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.MemorySpacePage, wire.MemorySpace]:
        from .api.memory_spaces import list_spaces as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        label=label, enabled=enabled, app_id=app_id, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, space_id: str) -> MemoriesSpacesSpaceId:
        return MemoriesSpacesSpaceId(self._client, self._bind("space_id", space_id))


class Subscriptions(Resource):
    async def create(self, *, body: wire.SubscriptionCreate) -> wire.CreatedSubscription:
        from .api.subscriptions import create_subscription as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SubscriptionPage, wire.Subscription]:
        from .api.subscriptions import list_subscriptions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, subscription_id: str) -> SubscriptionsSubscriptionId:
        return SubscriptionsSubscriptionId(self._client, self._bind("subscription_id", subscription_id))


class AssetsUploads(Resource):
    async def create(self, *, body: wire.UploadCreate, idempotency_key: str) -> wire.Upload:
        from .api.assets import create_upload as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed


class UsersMeKeys(Resource):
    async def create(self, *, body: wire.UserKeyCreate) -> wire.IssuedKey:
        from .api.tenancy import create_user_key as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), False, "none"
            )
        ).parsed

    def list(
        self, *, workspace_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ApiKeyPage, wire.ApiKey]:
        from .api.tenancy import list_user_keys as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(workspace_id=workspace_id, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, key_id: str) -> UsersMeKeysKeyId:
        return UsersMeKeysKeyId(self._client, self._bind("key_id", key_id))


class ProvidersWeb(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> wire.Provider:
        from .api.providers import create_web_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ProviderPage, wire.Provider]:
        from .api.providers import list_web_providers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, provider_id: str) -> ProvidersWebProviderId:
        return ProvidersWebProviderId(self._client, self._bind("provider_id", provider_id))


class OrganizationsOrganizationIdWorkspaces(Resource):
    async def create(self, *, body: wire.WorkspaceCreate) -> wire.Workspace:
        from .api.tenancy import create_workspace as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.WorkspacePage, wire.Workspace]:
        from .api.tenancy import list_organization_workspaces as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class WorkspacesWorkspaceIdInvitations(Resource):
    async def create(self, *, body: wire.InvitationCreate) -> wire.InvitationReceipt:
        from .api.tenancy import create_workspace_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.InvitationPage, wire.Invitation]:
        from .api.tenancy import list_workspace_invitations as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, workspace_id=self._bindings["workspace_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, invitation_id: str) -> WorkspacesWorkspaceIdInvitationsInvitationId:
        return WorkspacesWorkspaceIdInvitationsInvitationId(self._client, self._bind("invitation_id", invitation_id))


class WorkspacesWorkspaceIdInviteLinks(Resource):
    async def create(self, *, body: wire.InviteLinkCreate) -> wire.InviteLinkReceipt:
        from .api.tenancy import create_workspace_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (201,),
                False,
                "none",
            )
        ).parsed

    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.InviteLinkPage, wire.InviteLink]:
        from .api.tenancy import list_workspace_invite_links as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, workspace_id=self._bindings["workspace_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, link_id: str) -> WorkspacesWorkspaceIdInviteLinksLinkId:
        return WorkspacesWorkspaceIdInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class ConnectionsConnectionIdTools(Resource):
    async def list(self) -> wire.ToolPage:
        from .api.connections import list_connection_tools as endpoint

        return (
            await self._client._request(
                endpoint.build_request(connection_id=self._bindings["connection_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def definitions(self) -> ConnectionsConnectionIdToolsDefinitions:
        return ConnectionsConnectionIdToolsDefinitions(self._client, self._bindings)

    def __call__(self, tool_name: str) -> ConnectionsConnectionIdToolsToolName:
        return ConnectionsConnectionIdToolsToolName(self._client, self._bind("tool_name", tool_name))

    @property
    def index(self) -> ConnectionsConnectionIdToolsIndex:
        return ConnectionsConnectionIdToolsIndex(self._client, self._bindings)


class ConnectionsConnectionIdToolsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.Definitions | wire.TextRead:
        from .api.connections import define_connection_tools as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    name=name,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    connection_id=self._bindings["connection_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ProvidersConnectorsProviderIdApps(Resource):
    def list(
        self,
        *,
        query: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        refresh: bool | Omit = OMIT,
    ) -> CursorPage[wire.ConnectorAppPage, wire.ConnectorAppSummary]:
        from .api.connections import list_connector_apps as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        query=query,
                        limit=limit,
                        cursor=next_cursor,
                        refresh=refresh,
                        provider_id=self._bindings["provider_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, app: str) -> ProvidersConnectorsProviderIdAppsApp:
        return ProvidersConnectorsProviderIdAppsApp(self._client, self._bind("app", app))


class ProvidersConnectorsProviderIdAppsApp(Resource):
    async def get(self) -> wire.ConnectorApp:
        from .api.connections import get_connector_app as endpoint

        return (
            await self._client._request(
                endpoint.build_request(app=self._bindings["app"], provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def actions(self) -> ProvidersConnectorsProviderIdAppsAppActions:
        return ProvidersConnectorsProviderIdAppsAppActions(self._client, self._bindings)

    @property
    def event_types(self) -> ProvidersConnectorsProviderIdAppsAppEventTypes:
        return ProvidersConnectorsProviderIdAppsAppEventTypes(self._client, self._bindings)


class ProvidersConnectorsProviderIdAppsAppActions(Resource):
    async def list(self) -> wire.ConnectorActionPage:
        from .api.connections import list_connector_actions as endpoint

        return (
            await self._client._request(
                endpoint.build_request(app=self._bindings["app"], provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def definitions(self) -> ProvidersConnectorsProviderIdAppsAppActionsDefinitions:
        return ProvidersConnectorsProviderIdAppsAppActionsDefinitions(self._client, self._bindings)

    @property
    def index(self) -> ProvidersConnectorsProviderIdAppsAppActionsIndex:
        return ProvidersConnectorsProviderIdAppsAppActionsIndex(self._client, self._bindings)


class ProvidersConnectorsProviderIdAppsAppActionsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.Definitions | wire.TextRead:
        from .api.connections import define_connector_actions as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    name=name,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    app=self._bindings["app"],
                    provider_id=self._bindings["provider_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class AgentsToolsets(Resource):
    async def list(self, *, connection_ids: builtins.list[str] | Omit | None = OMIT) -> wire.ToolsetCatalog:
        from .api.agents import list_toolsets as endpoint

        return (
            await self._client._request(
                endpoint.build_request(connection_ids=connection_ids),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def definitions(self) -> AgentsToolsetsDefinitions:
        return AgentsToolsetsDefinitions(self._client, self._bindings)

    @property
    def index(self) -> AgentsToolsetsIndex:
        return AgentsToolsetsIndex(self._client, self._bindings)


class AgentsToolsetsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.Definitions | wire.TextRead:
        from .api.agents import define_toolsets as endpoint

        return (
            await self._client._request(
                endpoint.build_request(name=name, offset=offset, limit=limit, version=version, query=query),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class AgentsAgentIdAvatar(Resource):
    async def delete(self, *, if_match: str) -> wire.Agent:
        from .api.agents import delete_agent_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> File:
        from .api.agents import get_agent_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: File, if_match: str) -> wire.Agent:
        from .api.agents import put_agent_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersBrowsersProviderId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_browser_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_browser_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_browser_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_browser_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class BudgetsBudgetId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.budgets import delete_budget as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, budget_id=self._bindings["budget_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Budget:
        from .api.budgets import get_budget as endpoint

        return (
            await self._client._request(
                endpoint.build_request(budget_id=self._bindings["budget_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def reset(self, *, if_match: str) -> wire.Budget:
        from .api.budgets import reset_budget as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, budget_id=self._bindings["budget_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.BudgetUpdate, if_match: str) -> wire.Budget:
        from .api.budgets import update_budget as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, budget_id=self._bindings["budget_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class MetricsDashboardsDashboardId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.metrics_dashboards import delete_dashboard as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, dashboard_id=self._bindings["dashboard_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Dashboard:
        from .api.metrics_dashboards import get_dashboard as endpoint

        return (
            await self._client._request(
                endpoint.build_request(dashboard_id=self._bindings["dashboard_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.DashboardUpdate, if_match: str) -> wire.Dashboard:
        from .api.metrics_dashboards import update_dashboard as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, dashboard_id=self._bindings["dashboard_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class MetricsDevicesDeviceId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.monitoring_devices import delete_device as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, device_id=self._bindings["device_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Device:
        from .api.monitoring_devices import get_device as endpoint

        return (
            await self._client._request(
                endpoint.build_request(device_id=self._bindings["device_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def rotate_credential(self, *, if_match: str) -> wire.DeviceCredential:
        from .api.monitoring_devices import rotate_device_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, device_id=self._bindings["device_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.DeviceUpdate, if_match: str) -> wire.Device:
        from .api.monitoring_devices import update_device as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, device_id=self._bindings["device_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def metrics(self) -> MetricsDevicesDeviceIdMetrics:
        return MetricsDevicesDeviceIdMetrics(self._client, self._bindings)


class ProvidersEnvironmentsProviderId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_environment_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_environment_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_environment_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_environment_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def references(self) -> ProvidersEnvironmentsProviderIdReferences:
        return ProvidersEnvironmentsProviderIdReferences(self._client, self._bindings)


class MemoriesMemoryIdFilesPath(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.memories import delete_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, memory_id=self._bindings["memory_id"], path=self._bindings["path"]
                ),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def read(self) -> wire.MemoryFile:
        from .api.memories import read_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(memory_id=self._bindings["memory_id"], path=self._bindings["path"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: wire.MemoryFileReplace, if_match: str) -> wire.MemoryFile:
        from .api.memories import replace_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, if_match=if_match, memory_id=self._bindings["memory_id"], path=self._bindings["path"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersMemoriesProviderId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_memory_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_memory_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_memory_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_memory_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class MetricsDataSourcesSourceId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.metrics_data_sources import delete_metrics_data_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, source_id=self._bindings["source_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.DataSource:
        from .api.metrics_data_sources import get_metrics_data_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(source_id=self._bindings["source_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def query(self, *, body: wire.InstantQuery | wire.RangeQuery) -> wire.QueryResult:
        from .api.metrics_data_sources import query_metrics_data_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, source_id=self._bindings["source_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed

    async def update(self, *, body: wire.DataSourceUpdate, if_match: str) -> wire.DataSource:
        from .api.metrics_data_sources import update_metrics_data_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, source_id=self._bindings["source_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class OrganizationsOrganizationIdIcon(Resource):
    async def delete(self, *, if_match: str) -> wire.Organization:
        from .api.tenancy import delete_organization_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def get(self) -> File:
        from .api.tenancy import get_organization_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: File, if_match: str) -> wire.Organization:
        from .api.tenancy import put_organization_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class MemoriesMemoryIdRecordsRecordId(Resource):
    async def delete(self) -> None:
        from .api.memories import delete_record as endpoint

        return (
            await self._client._request(
                endpoint.build_request(memory_id=self._bindings["memory_id"], record_id=self._bindings["record_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def replace(self, *, body: wire.MemoryRecordText) -> wire.MemoryRecordView:
        from .api.memories import update_record as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, memory_id=self._bindings["memory_id"], record_id=self._bindings["record_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class SecretStoresStoreId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.secret_stores import delete_secret_store as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, store_id=self._bindings["store_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.SecretStore:
        from .api.secret_stores import get_secret_store as endpoint

        return (
            await self._client._request(
                endpoint.build_request(store_id=self._bindings["store_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> None:
        from .api.secret_stores import test_secret_store as endpoint

        return (
            await self._client._request(
                endpoint.build_request(store_id=self._bindings["store_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.SecretStoreUpdate, if_match: str) -> wire.SecretStore:
        from .api.secret_stores import update_secret_store as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, store_id=self._bindings["store_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class MemoriesSpacesSpaceId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.memory_spaces import delete_space as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, space_id=self._bindings["space_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.MemorySpace:
        from .api.memory_spaces import get_space as endpoint

        return (
            await self._client._request(
                endpoint.build_request(space_id=self._bindings["space_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.MemorySpaceUpdate, if_match: str) -> wire.MemorySpace:
        from .api.memory_spaces import update_space as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, space_id=self._bindings["space_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def organization(self) -> MemoriesSpacesSpaceIdOrganization:
        return MemoriesSpacesSpaceIdOrganization(self._client, self._bindings)

    @property
    def organizations(self) -> MemoriesSpacesSpaceIdOrganizations:
        return MemoriesSpacesSpaceIdOrganizations(self._client, self._bindings)

    @property
    def sessions(self) -> MemoriesSpacesSpaceIdSessions:
        return MemoriesSpacesSpaceIdSessions(self._client, self._bindings)


class SubscriptionsSubscriptionId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.subscriptions import delete_subscription as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, subscription_id=self._bindings["subscription_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Subscription:
        from .api.subscriptions import get_subscription as endpoint

        return (
            await self._client._request(
                endpoint.build_request(subscription_id=self._bindings["subscription_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.SubscriptionUpdate, if_match: str) -> wire.Subscription:
        from .api.subscriptions import update_subscription as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, subscription_id=self._bindings["subscription_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def deliveries(self) -> SubscriptionsSubscriptionIdDeliveries:
        return SubscriptionsSubscriptionIdDeliveries(self._client, self._bindings)


class UsersMeAvatar(Resource):
    async def delete(self, *, if_match: str) -> wire.Profile:
        from .api.tenancy import delete_user_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match), endpoint._parse_response, (200,), False, "none"
            )
        ).parsed

    async def replace(self, *, body: File, if_match: str) -> wire.Profile:
        from .api.tenancy import put_user_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), False, "none"
            )
        ).parsed


class ProvidersWebProviderId(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.providers import delete_web_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Provider:
        from .api.providers import get_web_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def test(self) -> wire.ProviderTest:
        from .api.providers import test_web_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> wire.Provider:
        from .api.providers import update_web_provider as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class WorkspacesWorkspaceIdIcon(Resource):
    async def delete(self, *, if_match: str) -> wire.Workspace:
        from .api.tenancy import delete_workspace_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def get(self) -> File:
        from .api.tenancy import get_workspace_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: File, if_match: str) -> wire.Workspace:
        from .api.tenancy import put_workspace_icon as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, workspace_id=self._bindings["workspace_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class ProvidersModelsProviderIdModels(Resource):
    async def get(self) -> list[wire.ProviderModel]:
        from .api.providers import discover_model_provider_models as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class EnvironmentsTemplatesTemplateId(Resource):
    async def duplicate(self, *, body: wire.TemplateDuplicate) -> wire.Template:
        from .api.environments import duplicate_environment_template as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, template_id=self._bindings["template_id"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Template:
        from .api.environments import get_environment_template as endpoint

        return (
            await self._client._request(
                endpoint.build_request(template_id=self._bindings["template_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.TemplateUpdate, if_match: str) -> wire.Template:
        from .api.environments import update_environment_template as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, template_id=self._bindings["template_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ModelsKey(Resource):
    async def duplicate(self, *, body: wire.ModelDuplicate) -> wire.Model:
        from .api.models import duplicate_model as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, key=self._bindings["key"]),
                endpoint._parse_response,
                (201,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.Model:
        from .api.models import get_model as endpoint

        return (
            await self._client._request(
                endpoint.build_request(key=self._bindings["key"]), endpoint._parse_response, (200,), True, "safe_read"
            )
        ).parsed

    async def pricing(self) -> wire.ModelPricing:
        from .api.models import get_model_pricing as endpoint

        return (
            await self._client._request(
                endpoint.build_request(key=self._bindings["key"]), endpoint._parse_response, (200,), True, "safe_read"
            )
        ).parsed

    async def update(self, *, body: wire.ModelUpdate, if_match: str) -> wire.Model:
        from .api.models import update_model as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, key=self._bindings["key"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ThreadsThreadIdInbox(Resource):
    def list(
        self,
        *,
        status: builtins.list[wire.EntryStatus] | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        kind: wire.EntryKind | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.EntryPage | wire.EntrySummaryPage, wire.EntrySummary | wire.InboxEntry]:
        from .api.runs import list_inbox as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        status=status,
                        view=view,
                        kind=kind,
                        limit=limit,
                        cursor=next_cursor,
                        thread_id=self._bindings["thread_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def reorder(self, *, body: wire.InboxOrder, if_match: str) -> wire.Thread:
        from .api.runs import reorder_inbox as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def create(self, *, body: wire.Message, idempotency_key: str) -> wire.SubmissionReceipt:
        from .api.runs import submit_message as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, idempotency_key=idempotency_key, thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    def __call__(self, entry_id: str) -> ThreadsThreadIdInboxEntryId:
        return ThreadsThreadIdInboxEntryId(self._client, self._bind("entry_id", entry_id))


class ThreadsThreadIdInboxEntryId(InboxMethods):
    async def edit(self, *, body: wire.EntryUpdate, if_match: str) -> wire.SubmissionReceipt:
        from .api.runs import edit_entry as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    if_match=if_match,
                    entry_id=self._bindings["entry_id"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetInboxEntrySectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.EntrySummary | wire.InboxEntry | wire.TextRead:
        from .api.runs import get_inbox_entry as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    entry_id=self._bindings["entry_id"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def withdraw(self, *, if_match: str) -> wire.SubmissionReceipt:
        from .api.runs import withdraw_entry as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, entry_id=self._bindings["entry_id"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ConnectorsTriggersTriggerId(Resource):
    async def enable(self, *, if_match: str) -> wire.ConnectorTrigger:
        from .api.connector_events import enable_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def get(self) -> wire.ConnectorTrigger:
        from .api.connector_events import get_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def pause(self, *, if_match: str) -> wire.ConnectorTrigger:
        from .api.connector_events import pause_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def reconcile(self, *, if_match: str) -> wire.ConnectorTrigger:
        from .api.connector_events import reconcile_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def retire(self, *, if_match: str) -> wire.ConnectorTrigger:
        from .api.connector_events import retire_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.TriggerUpdate, if_match: str) -> wire.ConnectorTrigger:
        from .api.connector_events import update_connector_trigger as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, trigger_id=self._bindings["trigger_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersEnvironmentsProviderIdReferences(Resource):
    async def get(self) -> wire.EnvironmentProviderReferences:
        from .api.providers import environment_provider_references as endpoint

        return (
            await self._client._request(
                endpoint.build_request(provider_id=self._bindings["provider_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ConnectionsConnectionIdToolsToolName(Resource):
    async def execute(self, *, body: wire.DirectArguments) -> wire.DirectResult:
        from .api.connections import execute_connection_tool as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, connection_id=self._bindings["connection_id"], tool_name=self._bindings["tool_name"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class AssetsAssetId(Resource):
    async def get(self) -> wire.Asset:
        from .api.assets import get_asset as endpoint

        return (
            await self._client._request(
                endpoint.build_request(asset_id=self._bindings["asset_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def retire(self, *, if_match: str) -> wire.Asset:
        from .api.assets import retire_asset as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, asset_id=self._bindings["asset_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def content(self) -> AssetsAssetIdContent:
        return AssetsAssetIdContent(self._client, self._bindings)


class ThreadsThreadIdBrowsers(Resource):
    async def get(self) -> wire.BrowserBindingsView:
        from .api.browsers import get_browser_bindings as endpoint

        return (
            await self._client._request(
                endpoint.build_request(thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: wire.BrowserBindingsUpdate, if_match: str) -> wire.BrowserBindingsView:
        from .api.browsers import replace_browser_bindings as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class SkillsBuiltin(Resource):
    async def list(self) -> wire.BuiltinSkillCatalog:
        from .api.agents import list_builtin_skills as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed

    def __call__(self, name: str) -> SkillsBuiltinName:
        return SkillsBuiltinName(self._client, self._bind("name", name))


class SkillsBuiltinName(Resource):
    async def get(self) -> wire.BuiltinSkillDetail:
        from .api.agents import get_builtin_skill as endpoint

        return (
            await self._client._request(
                endpoint.build_request(name=self._bindings["name"]), endpoint._parse_response, (200,), True, "safe_read"
            )
        ).parsed

    @property
    def content(self) -> SkillsBuiltinNameContent:
        return SkillsBuiltinNameContent(self._client, self._bindings)


class EnvironmentsEnvironmentIdMetrics(Resource):
    async def query(self, *, body: wire.EnvironmentQuery) -> wire.LocalResult | wire.QueryResult:
        from .api.environments import query_environment_metrics as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed

    @property
    def collector(self) -> EnvironmentsEnvironmentIdMetricsCollector:
        return EnvironmentsEnvironmentIdMetricsCollector(self._client, self._bindings)


class EnvironmentsEnvironmentIdMetricsCollector(Resource):
    async def get(self) -> wire.CollectorStatus:
        from .api.environments import get_collector_status as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ConnectorsEvents(Resource):
    def list(
        self, *, trigger_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.EventPage, wire.ConnectorEvent]:
        from .api.connector_events import list_connector_events as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(trigger_id=trigger_id, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, event_id: str) -> ConnectorsEventsEventId:
        return ConnectorsEventsEventId(self._client, self._bind("event_id", event_id))


class ConnectorsEventsEventId(Resource):
    async def get(self) -> wire.ConnectorEvent:
        from .api.connector_events import get_connector_event as endpoint

        return (
            await self._client._request(
                endpoint.build_request(event_id=self._bindings["event_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def retry(self, *, if_match: str) -> wire.ConnectorEvent:
        from .api.connector_events import retry_connector_event as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, event_id=self._bindings["event_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class ProvidersConnectorsProviderIdAppsAppEventTypes(Resource):
    async def list(self, *, refresh: bool | Omit = OMIT) -> wire.EventTypePage:
        from .api.connector_events import list_connector_event_types as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    refresh=refresh, app=self._bindings["app"], provider_id=self._bindings["provider_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, event_type: str) -> ProvidersConnectorsProviderIdAppsAppEventTypesEventType:
        return ProvidersConnectorsProviderIdAppsAppEventTypesEventType(
            self._client, self._bind("event_type", event_type)
        )


class ProvidersConnectorsProviderIdAppsAppEventTypesEventType(Resource):
    async def get(self) -> wire.EventType:
        from .api.connector_events import get_connector_event_type as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    app=self._bindings["app"],
                    event_type=self._bindings["event_type"],
                    provider_id=self._bindings["provider_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class MetricsDashboardsPreset(Resource):
    async def get(self) -> wire.DashboardConfig:
        from .api.metrics_dashboards import get_dashboard_preset as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class SubscriptionsSubscriptionIdDeliveries(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.DeliveryPage, wire.WebhookDelivery]:
        from .api.subscriptions import list_deliveries as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, subscription_id=self._bindings["subscription_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, delivery_id: str) -> SubscriptionsSubscriptionIdDeliveriesDeliveryId:
        return SubscriptionsSubscriptionIdDeliveriesDeliveryId(self._client, self._bind("delivery_id", delivery_id))


class SubscriptionsSubscriptionIdDeliveriesDeliveryId(Resource):
    async def get(self) -> wire.WebhookDelivery:
        from .api.subscriptions import get_delivery as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    delivery_id=self._bindings["delivery_id"], subscription_id=self._bindings["subscription_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def redeliver(self) -> wire.WebhookDelivery:
        from .api.subscriptions import redeliver as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    delivery_id=self._bindings["delivery_id"], subscription_id=self._bindings["subscription_id"]
                ),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed


class EnvironmentsEnvironmentIdDesktopControl(Resource):
    async def get(self) -> wire.Control:
        from .api.environments import get_desktop_control as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def renew(self, *, body: wire.Renew) -> wire.Control:
        from .api.environments import renew_desktop_control as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def handback(self, *, if_match: str) -> wire.Control:
        from .api.environments import return_desktop_control as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def takeover(self, *, body: wire.DesktopTakeover, if_match: str) -> wire.Control:
        from .api.environments import take_over_desktop as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class EnvironmentsEgressCredentialsCredentialId(Resource):
    async def get(self) -> wire.Credential:
        from .api.egress_credentials import get_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def refresh(self) -> wire.Credential:
        from .api.egress_credentials import refresh_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def revoke(self, *, if_match: str) -> wire.Credential:
        from .api.egress_credentials import revoke_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed

    async def sync(self) -> wire.Credential:
        from .api.egress_credentials import sync_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.CredentialUpdate, if_match: str) -> wire.Credential:
        from .api.egress_credentials import update_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def sessions(self) -> EnvironmentsEgressCredentialsCredentialIdSessions:
        return EnvironmentsEgressCredentialsCredentialIdSessions(self._client, self._bindings)

    @property
    def value(self) -> EnvironmentsEgressCredentialsCredentialIdValue:
        return EnvironmentsEgressCredentialsCredentialIdValue(self._client, self._bindings)


class EnvironmentsEnvironmentIdCreation(Resource):
    async def get(self) -> wire.CreationProgress | None:
        from .api.environments import get_environment_creation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class EnvironmentsEnvironmentIdDesktopPreview(Resource):
    async def get(self) -> File:
        from .api.environments import get_environment_desktop_preview as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class FindingsFindingId(Resource):
    async def get(self) -> wire.Finding:
        from .api.findings import get_finding as endpoint

        return (
            await self._client._request(
                endpoint.build_request(finding_id=self._bindings["finding_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.FindingUpdate, if_match: str) -> wire.Finding:
        from .api.findings import update_finding as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, finding_id=self._bindings["finding_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def recurrences(self) -> FindingsFindingIdRecurrences:
        return FindingsFindingIdRecurrences(self._client, self._bindings)


class FindingsAnalyses(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.AnalysisPage, wire.Analysis]:
        from .api.findings import list_finding_analyses as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def create(self, *, body: wire.AnalysisCreate, idempotency_key: str) -> wire.Analysis:
        from .api.findings import start_analysis as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, idempotency_key=idempotency_key),
                endpoint._parse_response,
                (200, 201),
                True,
                "idempotent_keyed_post",
            )
        ).parsed

    def __call__(self, analysis_id: str) -> FindingsAnalysesAnalysisId:
        return FindingsAnalysesAnalysisId(self._client, self._bind("analysis_id", analysis_id))


class FindingsAnalysesAnalysisId(Resource):
    async def get(self) -> wire.Analysis:
        from .api.findings import get_finding_analysis as endpoint

        return (
            await self._client._request(
                endpoint.build_request(analysis_id=self._bindings["analysis_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class FindingsAutomationStatus(Resource):
    async def get(self) -> wire.AutomationStatus:
        from .api.findings import get_finding_automation_status as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class EnvironmentsEnvironmentIdKubernetes(Resource):
    @property
    def diagnostics(self) -> EnvironmentsEnvironmentIdKubernetesDiagnostics:
        return EnvironmentsEnvironmentIdKubernetesDiagnostics(self._client, self._bindings)

    @property
    def logs(self) -> EnvironmentsEnvironmentIdKubernetesLogs:
        return EnvironmentsEnvironmentIdKubernetesLogs(self._client, self._bindings)


class EnvironmentsEnvironmentIdKubernetesDiagnostics(Resource):
    async def get(self) -> wire.InstanceDiagnostics:
        from .api.environments import get_kubernetes_environment_diagnostics as endpoint

        return (
            await self._client._request(
                endpoint.build_request(environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class EnvironmentsEnvironmentIdKubernetesLogs(Resource):
    async def get(
        self, *, container: str | Omit | None = OMIT, previous: bool | Omit = OMIT, tail_lines: int | Omit = OMIT
    ) -> wire.Logs:
        from .api.environments import get_kubernetes_environment_logs as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    container=container,
                    previous=previous,
                    tail_lines=tail_lines,
                    environment_id=self._bindings["environment_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ModelsMediaDefaults(Resource):
    async def get(self) -> wire.MediaDefaults:
        from .api.models import get_media_defaults as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed

    async def replace(self, *, body: wire.MediaUnderstandingSelection, if_match: str) -> wire.MediaDefaults:
        from .api.models import replace_media_defaults as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), True, "none"
            )
        ).parsed


class MemoriesMemoryIdOrganization(Resource):
    async def get(self) -> wire.MemoryAutomation:
        from .api.memory_organizations import get_memory_automation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: wire.OrganizationPolicy, if_match: str) -> wire.MemoryAutomation:
        from .api.memory_organizations import update_memory_automation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class MemoriesMemoryIdRevisions(Resource):
    def list(
        self,
        *,
        path: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.MemoryRevisionPage, wire.MemoryRevision]:
        from .api.memories import list_memory_revisions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        path=path, run_id=run_id, limit=limit, cursor=next_cursor, memory_id=self._bindings["memory_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def delete(self, *, path: str) -> wire.HistoryPurge:
        from .api.memories import purge_history as endpoint

        return (
            await self._client._request(
                endpoint.build_request(path=path, memory_id=self._bindings["memory_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    def __call__(self, seq: int) -> MemoriesMemoryIdRevisionsSeq:
        return MemoriesMemoryIdRevisionsSeq(self._client, self._bind("seq", seq))


class MemoriesMemoryIdRevisionsSeq(Resource):
    async def get(self) -> wire.MemoryRevisionDetail:
        from .api.memories import get_memory_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(memory_id=self._bindings["memory_id"], seq=self._bindings["seq"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def restore(self, *, if_match: str | Omit | None = OMIT) -> wire.MemoryFileState:
        from .api.memories import restore_memory_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, memory_id=self._bindings["memory_id"], seq=self._bindings["seq"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class SessionsSessionId(Resource):
    async def get(self) -> wire.Session:
        from .api.runs import get_session as endpoint

        return (
            await self._client._request(
                endpoint.build_request(session_id=self._bindings["session_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def stream(self) -> SessionStream:
        from ..session_streaming import SessionStream
        from .api.runs import session_stream as endpoint

        return SessionStream(self, endpoint.build_request(session_id=self._bindings["session_id"]))

    async def update(self, *, body: wire.SessionUpdate, if_match: str) -> wire.Session:
        from .api.runs import update_session as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, session_id=self._bindings["session_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def message_authors(self) -> SessionsSessionIdMessageAuthors:
        return SessionsSessionIdMessageAuthors(self._client, self._bindings)

    @property
    def threads(self) -> SessionsSessionIdThreads:
        return SessionsSessionIdThreads(self._client, self._bindings)


class SessionsSessionIdMessageAuthors(Resource):
    async def get(self, *, entry_id: list[str]) -> wire.MessageAuthors:
        from .api.runs import get_message_authors as endpoint

        return (
            await self._client._request(
                endpoint.build_request(entry_id=entry_id, session_id=self._bindings["session_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class MetricsDataSourcesCapabilities(Resource):
    async def get(self) -> wire.Capabilities:
        from .api.metrics_data_sources import get_metrics_capabilities as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class MetricsDataSourcesDeploymentPreset(Resource):
    async def get(self) -> wire.DeploymentPreset | None:
        from .api.metrics_data_sources import get_metrics_deployment_preset as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class ModelsCatalog(Resource):
    def list(
        self,
        *,
        provider: str | Omit | None = OMIT,
        model: str | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        query: str | Omit | None = OMIT,
        capability: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
        section: wire.GetModelCatalogSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        text_limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
    ) -> CursorPage[wire.ModelCatalog | wire.ModelCatalogPage | wire.TextRead, wire.CatalogModel | wire.ModelSummary]:
        from .api.models import get_model_catalog as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        provider=provider,
                        model=model,
                        view=view,
                        query=query,
                        capability=capability,
                        limit=limit,
                        cursor=next_cursor,
                        section=section,
                        offset=offset,
                        text_limit=text_limit,
                        version=version,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class MemoriesOrganizationsOrganizationIdCandidateDiff(Resource):
    async def get(self, *, path: str) -> wire.CandidateDiff:
        from .api.memory_organizations import get_organization_candidate_diff as endpoint

        return (
            await self._client._request(
                endpoint.build_request(path=path, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class MemoriesOrganizationsOrganizationIdCandidateFile(Resource):
    async def get(self, *, path: str, candidate_seq: int) -> wire.CandidateFile:
        from .api.memory_organizations import get_organization_candidate_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    path=path, candidate_seq=candidate_seq, organization_id=self._bindings["organization_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class MemoriesOrganizationsOrganizationIdCandidateReplacement(Resource):
    async def get(self, *, candidate_seq: int, target_seq: int) -> wire.CandidateReplacement:
        from .api.memory_organizations import get_organization_candidate_replacement as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    candidate_seq=candidate_seq,
                    target_seq=target_seq,
                    organization_id=self._bindings["organization_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ConnectionsRedirectUri(Resource):
    async def get(self) -> wire.OAuthRedirect:
        from .api.connections import get_redirect_uri as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed


class RunsRunIdAgent(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetRunAgentSectionType0 | Omit | None = OMIT,
        part: wire.GetRunAgentPart | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.RunAgent | wire.RunAgentSummary | wire.TextRead:
        from .api.runs import get_run_agent as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    section=section,
                    part=part,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    run_id=self._bindings["run_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class RunsRunIdAttempts(Resource):
    async def list(self) -> wire.Attempts:
        from .api.runs import list_run_attempts as endpoint

        return (
            await self._client._request(
                endpoint.build_request(run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, attempt_id: str) -> RunsRunIdAttemptsAttemptId:
        return RunsRunIdAttemptsAttemptId(self._client, self._bind("attempt_id", attempt_id))


class RunsRunIdAttemptsAttemptId(Resource):
    async def get(self) -> wire.AttemptView:
        from .api.runs import get_run_attempt as endpoint

        return (
            await self._client._request(
                endpoint.build_request(attempt_id=self._bindings["attempt_id"], run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def trace(self) -> RunsRunIdAttemptsAttemptIdTrace:
        return RunsRunIdAttemptsAttemptIdTrace(self._client, self._bindings)


class RunsRunIdContents(Resource):
    def __call__(self, content_id: str) -> RunsRunIdContentsContentId:
        return RunsRunIdContentsContentId(self._client, self._bind("content_id", content_id))


class RunsRunIdContentsContentId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.ContentSummary | wire.RunContent | wire.TextRead:
        from .api.runs import get_run_content as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    content_id=self._bindings["content_id"],
                    run_id=self._bindings["run_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class RunsRunIdLineage(Resource):
    def list(
        self, *, cursor: str | Omit | None = OMIT, limit: int | Omit = OMIT
    ) -> CursorPage[wire.RunPage, wire.RunListItem]:
        from .api.runs import get_run_lineage as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(cursor=next_cursor, limit=limit, run_id=self._bindings["run_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class SchedulesScheduleIdOccurrences(Resource):
    def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        status: wire.OccurrenceStatus | Omit | None = OMIT,
        trigger: wire.ScheduleTrigger | Omit | None = OMIT,
        created_after: datetime.datetime | Omit | None = OMIT,
        created_before: datetime.datetime | Omit | None = OMIT,
        unfinished: bool | Omit | None = OMIT,
        include: Literal["execution"] | Omit | None = OMIT,
    ) -> CursorPage[wire.OccurrencePage, wire.OccurrenceSummary]:
        from .api.schedules import list_schedule_occurrences as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        cursor=next_cursor,
                        status=status,
                        trigger=trigger,
                        created_after=created_after,
                        created_before=created_before,
                        unfinished=unfinished,
                        include=include,
                        schedule_id=self._bindings["schedule_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, occurrence_id: str) -> SchedulesScheduleIdOccurrencesOccurrenceId:
        return SchedulesScheduleIdOccurrencesOccurrenceId(self._client, self._bind("occurrence_id", occurrence_id))


class SchedulesScheduleIdOccurrencesOccurrenceId(Resource):
    async def get(self, *, include: Literal["execution"] | Omit | None = OMIT) -> wire.Occurrence:
        from .api.schedules import get_schedule_occurrence as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    include=include,
                    occurrence_id=self._bindings["occurrence_id"],
                    schedule_id=self._bindings["schedule_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class SchedulesScheduleIdStatus(Resource):
    async def get(self) -> wire.ScheduleStatus:
        from .api.schedules import get_schedule_status as endpoint

        return (
            await self._client._request(
                endpoint.build_request(schedule_id=self._bindings["schedule_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class ThreadsThreadIdSessionBindings(Resource):
    def __call__(self, environment_id: str) -> ThreadsThreadIdSessionBindingsEnvironmentId:
        return ThreadsThreadIdSessionBindingsEnvironmentId(self._client, self._bind("environment_id", environment_id))


class ThreadsThreadIdSessionBindingsEnvironmentId(Resource):
    def __call__(self, name: str) -> ThreadsThreadIdSessionBindingsEnvironmentIdName:
        return ThreadsThreadIdSessionBindingsEnvironmentIdName(self._client, self._bind("name", name))


class ThreadsThreadIdSessionBindingsEnvironmentIdName(Resource):
    async def get(self) -> wire.SessionBindingView:
        from .api.environments import get_session_binding as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    environment_id=self._bindings["environment_id"],
                    name=self._bindings["name"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def replace(self, *, body: wire.SessionBindingUpdate, if_match: str) -> wire.SessionBindingView:
        from .api.environments import update_session_binding as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    if_match=if_match,
                    environment_id=self._bindings["environment_id"],
                    name=self._bindings["name"],
                    thread_id=self._bindings["thread_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class SkillsSkillIdRevisionsRevisionId(Resource):
    async def get(self) -> wire.SkillRevision:
        from .api.skills import get_skill_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    async def set_default(self, *, if_match: str) -> wire.Skill:
        from .api.skills import set_default_skill_revision as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed

    @property
    def content(self) -> SkillsSkillIdRevisionsRevisionIdContent:
        return SkillsSkillIdRevisionsRevisionIdContent(self._client, self._bindings)

    @property
    def files(self) -> SkillsSkillIdRevisionsRevisionIdFiles:
        return SkillsSkillIdRevisionsRevisionIdFiles(self._client, self._bindings)


class MemoriesSpacesSpaceIdOrganization(Resource):
    async def get(self) -> wire.SpaceOrganizationStatus:
        from .api.memory_spaces import get_space_organization as endpoint

        return (
            await self._client._request(
                endpoint.build_request(space_id=self._bindings["space_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class Traces(Resource):
    def list(
        self,
        *,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        skill_available: str | Omit | None = OMIT,
        skill_accessed: str | Omit | None = OMIT,
        attribute: builtins.list[str] | Omit | None = OMIT,
        started_after: datetime.datetime | Omit | None = OMIT,
        started_before: datetime.datetime | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        status: wire.ListTracesStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SpanPage | wire.SpanReadPage, wire.Span | wire.SpanOverview | wire.SpanSummary]:
        from .api.runs import list_traces as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        session_id=session_id,
                        thread_id=thread_id,
                        run_id=run_id,
                        agent_id=agent_id,
                        skill_available=skill_available,
                        skill_accessed=skill_accessed,
                        attribute=attribute,
                        started_after=started_after,
                        started_before=started_before,
                        view=view,
                        status=status,
                        kind=kind,
                        tool_name=tool_name,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, trace_id: str) -> TracesTraceId:
        return TracesTraceId(self._client, self._bind("trace_id", trace_id))

    @property
    def backend(self) -> TracesBackend:
        return TracesBackend(self._client, self._bindings)

    @property
    def search(self) -> TracesSearch:
        return TracesSearch(self._client, self._bindings)


class TracesTraceId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetTraceSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.Span | wire.SpanSummary | wire.TextRead:
        from .api.runs import get_trace as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    view=view,
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    trace_id=self._bindings["trace_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def spans(self) -> TracesTraceIdSpans:
        return TracesTraceIdSpans(self._client, self._bindings)


class TracesBackend(Resource):
    async def get(self) -> wire.TraceBackend:
        from .api.runs import get_trace_backend as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class TracesTraceIdSpans(Resource):
    def list(
        self,
        *,
        view: wire.ListTraceSpansView | Omit = OMIT,
        status: wire.ListTraceSpansStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SpanPage | wire.SpanReadPage, wire.Span | wire.SpanOverview | wire.SpanSummary]:
        from .api.runs import list_trace_spans as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        view=view,
                        status=status,
                        kind=kind,
                        tool_name=tool_name,
                        limit=limit,
                        cursor=next_cursor,
                        trace_id=self._bindings["trace_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, span_id: str) -> TracesTraceIdSpansSpanId:
        return TracesTraceIdSpansSpanId(self._client, self._bind("span_id", span_id))


class TracesTraceIdSpansSpanId(Resource):
    async def get(self) -> wire.Span:
        from .api.runs import get_trace_span as endpoint

        return (
            await self._client._request(
                endpoint.build_request(span_id=self._bindings["span_id"], trace_id=self._bindings["trace_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    @property
    def content(self) -> TracesTraceIdSpansSpanIdContent:
        return TracesTraceIdSpansSpanIdContent(self._client, self._bindings)


class OrganizationsOrganizationIdUpdateNotices(Resource):
    async def get(self) -> wire.UpdateNotices:
        from .api.tenancy import get_update_notices as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed


class UsersUserId(Resource):
    @property
    def avatar(self) -> UsersUserIdAvatar:
        return UsersUserIdAvatar(self._client, self._bindings)


class UsersUserIdAvatar(Resource):
    async def get(self) -> File:
        from .api.tenancy import get_user_avatar as endpoint

        return (
            await self._client._request(
                endpoint.build_request(user_id=self._bindings["user_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed


class AssetsStorage(Resource):
    async def get(self) -> wire.WorkspaceStorage:
        from .api.assets import get_workspace_storage as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class ConnectionsConnectionIdToolsIndex(Resource):
    def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.CatalogIndex, wire.CatalogIndexItem]:
        from .api.connections import index_connection_tools as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        query=query, limit=limit, cursor=next_cursor, connection_id=self._bindings["connection_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class ProvidersConnectorsProviderIdAppsAppActionsIndex(Resource):
    def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.CatalogIndex, wire.CatalogIndexItem]:
        from .api.connections import index_connector_actions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        query=query,
                        limit=limit,
                        cursor=next_cursor,
                        app=self._bindings["app"],
                        provider_id=self._bindings["provider_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class AgentsToolsetsIndex(Resource):
    def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.CatalogIndex, wire.CatalogIndexItem]:
        from .api.agents import index_toolsets as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(query=query, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsersMeAuditEvents(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.AuditPage, wire.AuditEvent]:
        from .api.tenancy import list_account_audit_events as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class OrganizationsOrganizationIdAppPlugins(Resource):
    async def list(self) -> wire.AppPlugins:
        from .api.app_plugins import list_app_plugins as endpoint

        return (
            await self._client._request(
                endpoint.build_request(organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "safe_read",
            )
        ).parsed

    async def update(self, *, body: wire.AppThemeUpdate, if_match: str) -> wire.AppPlugins:
        from .api.app_plugins import update_app_plugin_defaults as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    def __call__(self, app_id: str) -> OrganizationsOrganizationIdAppPluginsAppId:
        return OrganizationsOrganizationIdAppPluginsAppId(self._client, self._bind("app_id", app_id))


class RunsRunIdAttemptsAttemptIdTrace(Resource):
    def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        status: wire.ListAttemptSpansStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.SpanPage | wire.SpanReadPage, wire.Span | wire.SpanOverview | wire.SpanSummary]:
        from .api.runs import list_attempt_spans as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        view=view,
                        status=status,
                        kind=kind,
                        tool_name=tool_name,
                        limit=limit,
                        cursor=next_cursor,
                        attempt_id=self._bindings["attempt_id"],
                        run_id=self._bindings["run_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class EnvironmentsEgressCredentialsCredentialIdSessions(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SessionCredentialPage, wire.SessionCredential]:
        from .api.egress_credentials import list_credential_sessions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, credential_id=self._bindings["credential_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class EnvironmentsEnvironmentIdCredentialSessions(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SessionCredentialPage, wire.SessionCredential]:
        from .api.egress_credentials import list_environment_credential_sessions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, environment_id=self._bindings["environment_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class FindingsFindingIdRecurrences(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.RecurrencePage, wire.FindingRecurrence]:
        from .api.findings import list_finding_recurrences as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, finding_id=self._bindings["finding_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsersMeLoginSessions(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.LoginSessionPage, wire.LoginSession]:
        from .api.tenancy import list_login_sessions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, session_id: str) -> UsersMeLoginSessionsSessionId:
        return UsersMeLoginSessionsSessionId(self._client, self._bind("session_id", session_id))


class RunsRunIdMcpInputs(Resource):
    async def list(self) -> builtins.list[wire.McpElicitation]:
        from .api.runs import list_mcp_inputs as endpoint

        return (
            await self._client._request(
                endpoint.build_request(run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, request_id: str) -> RunsRunIdMcpInputsRequestId:
        return RunsRunIdMcpInputsRequestId(self._client, self._bind("request_id", request_id))


class ConnectionsMcpServers(Resource):
    def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.McpServerPage, wire.McpServer]:
        from .api.connections import list_mcp_servers as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(query=query, limit=limit, cursor=next_cursor),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class OrganizationsOrganizationIdMembers(Resource):
    def list(
        self,
        *,
        kind: wire.ListMembersKindType0 | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.MemberPage, wire.PrincipalSummary]:
        from .api.tenancy import list_members as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        kind=kind, limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, user_id: str) -> OrganizationsOrganizationIdMembersUserId:
        return OrganizationsOrganizationIdMembersUserId(self._client, self._bind("user_id", user_id))


class MemoriesGuidancePresets(Resource):
    async def list(self) -> wire.MemoryGuidancePresets:
        from .api.memories import list_memory_guidance_presets as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class OrganizationsOrganizationIdAuditEvents(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.AuditPage, wire.AuditEvent]:
        from .api.tenancy import list_organization_audit_events as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, organization_id=self._bindings["organization_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class AgentsPlugins(Resource):
    async def list(self) -> wire.PluginCatalog:
        from .api.agents import list_plugins as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read")
        ).parsed


class ProvidersTypes(Resource):
    def __call__(self, kind: wire.ListProviderTypesKind) -> ProvidersTypesKind:
        return ProvidersTypesKind(self._client, self._bind("kind", kind))


class ProvidersTypesKind(Resource):
    async def list(self) -> wire.ProviderTypePage:
        from .api.providers import list_provider_types as endpoint

        return (
            await self._client._request(
                endpoint.build_request(kind=self._bindings["kind"]), endpoint._parse_response, (200,), True, "safe_read"
            )
        ).parsed


class RunsRunIdItems(Resource):
    async def get(
        self,
        *,
        before: int | Omit | None = OMIT,
        after: int | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        kind: wire.ItemKind | Omit | None = OMIT,
        state: wire.ItemState | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
    ) -> wire.ItemPage | wire.RunItems:
        from .api.runs import list_run_items as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    before=before,
                    after=after,
                    limit=limit,
                    view=view,
                    kind=kind,
                    state=state,
                    tool_name=tool_name,
                    run_id=self._bindings["run_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed

    def __call__(self, item_id: str) -> RunsRunIdItemsItemId:
        return RunsRunIdItemsItemId(self._client, self._bind("item_id", item_id))


class UsageRuns(Resource):
    def list(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        ingested_after: datetime.datetime | Omit | None = OMIT,
        ingested_before: datetime.datetime | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.RunUsagePage, wire.RunUsage]:
        from .api.usage import list_run_usage as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        run_id=run_id,
                        thread_id=thread_id,
                        session_id=session_id,
                        ingested_after=ingested_after,
                        ingested_before=ingested_before,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class WorkspacesWorkspaceIdServiceAccountsAccountIdConnections(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, ready_only: bool | Omit = OMIT
    ) -> CursorPage[wire.ConnectionAccessPage, wire.ConnectionAccess]:
        from .api.connections import list_service_account_connections as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        cursor=next_cursor,
                        ready_only=ready_only,
                        account_id=self._bindings["account_id"],
                        workspace_id=self._bindings["workspace_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, connection_id: str) -> WorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId:
        return WorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId(
            self._client, self._bind("connection_id", connection_id)
        )


class SessionsSessionIdThreads(Resource):
    def list(
        self,
        *,
        origin: builtins.list[wire.ListSessionThreadsOriginType0Item] | Omit | None = OMIT,
        thread_id: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.ThreadNavigationPage, wire.ThreadNavigation]:
        from .api.runs import list_session_threads as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        origin=origin,
                        thread_id=thread_id,
                        limit=limit,
                        cursor=next_cursor,
                        session_id=self._bindings["session_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsageSessions(Resource):
    def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        agent_id: str,
    ) -> CursorPage[wire.SessionUsagePage, wire.SessionUsage]:
        from .api.usage import list_session_usage as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        start=start,
                        end=end,
                        principal_id=principal_id,
                        limit=limit,
                        cursor=next_cursor,
                        agent_id=agent_id,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class MemoriesSpacesSpaceIdOrganizations(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.RunPage, wire.RunListItem]:
        from .api.memory_spaces import list_space_organizations as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, space_id=self._bindings["space_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    async def create(self) -> wire.SpaceOrganizationStatus:
        from .api.memory_spaces import organize_space as endpoint

        return (
            await self._client._request(
                endpoint.build_request(space_id=self._bindings["space_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed


class MemoriesSpacesSpaceIdSessions(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.SessionPage, wire.Session]:
        from .api.memory_spaces import list_space_sessions as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(limit=limit, cursor=next_cursor, space_id=self._bindings["space_id"]),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class ThreadsThreadIdRuns(Resource):
    def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        anchor: str | Omit | None = OMIT,
        sort: wire.ListThreadRunsSortType0 | Omit | None = OMIT,
        direction: wire.ListThreadRunsDirection | Omit = OMIT,
    ) -> CursorPage[wire.ThreadRunPage, wire.ThreadRunItem]:
        from .api.runs import list_thread_runs as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit,
                        cursor=next_cursor,
                        anchor=anchor if next_cursor == cursor else OMIT,
                        sort=sort,
                        direction=direction,
                        thread_id=self._bindings["thread_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsageMembers(Resource):
    def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.MemberUsagePage, wire.MemberUsage]:
        from .api.usage import list_usage_members as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        start=start, end=end, principal_id=principal_id, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class WorkspacesWorkspaceIdAuditEvents(Resource):
    def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.AuditPage, wire.AuditEvent]:
        from .api.tenancy import list_workspace_audit_events as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        limit=limit, cursor=next_cursor, workspace_id=self._bindings["workspace_id"]
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class WorkspacesWorkspaceIdKeys(Resource):
    def list(
        self, *, principal_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> CursorPage[wire.ApiKeyPage, wire.ApiKey]:
        from .api.tenancy import list_workspace_keys as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        principal_id=principal_id,
                        limit=limit,
                        cursor=next_cursor,
                        workspace_id=self._bindings["workspace_id"],
                    ),
                    endpoint._parse_response,
                    (200,),
                    False,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)

    def __call__(self, key_id: str) -> WorkspacesWorkspaceIdKeysKeyId:
        return WorkspacesWorkspaceIdKeysKeyId(self._client, self._bind("key_id", key_id))


class UsageRecords(Resource):
    def __call__(self, record_id: str) -> UsageRecordsRecordId:
        return UsageRecordsRecordId(self._client, self._bind("record_id", record_id))


class UsageRecordsRecordId(Resource):
    @property
    def metrics(self) -> UsageRecordsRecordIdMetrics:
        return UsageRecordsRecordIdMetrics(self._client, self._bindings)


class UsageRecordsRecordIdMetrics(Resource):
    async def get(self) -> wire.ModelRequestMetrics:
        from .api.usage import model_request_metrics as endpoint

        return (
            await self._client._request(
                endpoint.build_request(record_id=self._bindings["record_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class RunsRunIdAppsAppIdOpen(Resource):
    async def create(self) -> wire.OpenedApp:
        from .api.runs import open_run_app as endpoint

        return (
            await self._client._request(
                endpoint.build_request(app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class SchedulesPreview(Resource):
    async def create(self, *, body: wire.SchedulePreviewRequest) -> wire.SchedulePreview:
        from .api.schedules import preview_schedule as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
            )
        ).parsed


class MetricsDevicesDeviceIdMetrics(Resource):
    async def query(self, *, body: wire.EnvironmentQuery) -> wire.LocalResult | wire.QueryResult:
        from .api.monitoring_devices import query_device_metrics as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, device_id=self._bindings["device_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_repeat_post",
            )
        ).parsed


class AssetsAssetIdContent(Resource):
    async def get(self) -> File:
        from .api.assets import read_asset_content as endpoint

        return (
            await self._client._request(
                endpoint.build_request(asset_id=self._bindings["asset_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class SkillsBuiltinNameContent(Resource):
    async def get(self, *, package_digest: str | Omit | None = OMIT) -> File:
        from .api.agents import read_builtin_skill_archive as endpoint

        return (
            await self._client._request(
                endpoint.build_request(package_digest=package_digest, name=self._bindings["name"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class RunsRunIdAppsAppIdResources(Resource):
    @property
    def read(self) -> RunsRunIdAppsAppIdResourcesRead:
        return RunsRunIdAppsAppIdResourcesRead(self._client, self._bindings)


class RunsRunIdAppsAppIdResourcesRead(Resource):
    async def create(self, *, body: wire.AppResourceRead) -> wire.AppResource:
        from .api.runs import read_run_app_resource as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class RunsRunIdItemsItemId(Resource):
    @property
    def content(self) -> RunsRunIdItemsItemIdContent:
        return RunsRunIdItemsItemIdContent(self._client, self._bindings)


class RunsRunIdItemsItemIdContent(Resource):
    async def get(
        self,
        *,
        ordinal: int,
        field: wire.ReadRunItemContentField | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.TextRead:
        from .api.runs import read_run_item_content as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    ordinal=ordinal,
                    field=field,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    item_id=self._bindings["item_id"],
                    run_id=self._bindings["run_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class SkillsSkillIdRevisionsRevisionIdContent(Resource):
    async def get(self) -> File:
        from .api.skills import read_skill_archive as endpoint

        return (
            await self._client._request(
                endpoint.build_request(revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class SkillsSkillIdRevisionsRevisionIdFiles(Resource):
    def __call__(self, path: str) -> SkillsSkillIdRevisionsRevisionIdFilesPath:
        return SkillsSkillIdRevisionsRevisionIdFilesPath(self._client, self._bind("path", path))


class SkillsSkillIdRevisionsRevisionIdFilesPath(Resource):
    async def get(self) -> File:
        from .api.skills import read_skill_file as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    path=self._bindings["path"],
                    revision_id=self._bindings["revision_id"],
                    skill_id=self._bindings["skill_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class TracesTraceIdSpansSpanIdContent(Resource):
    async def get(
        self,
        *,
        section: wire.ReadSpanContentSection | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> wire.TextRead:
        from .api.runs import read_span_content as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    section=section,
                    offset=offset,
                    limit=limit,
                    version=version,
                    query=query,
                    span_id=self._bindings["span_id"],
                    trace_id=self._bindings["trace_id"],
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class AuthInviteLinks(Resource):
    def __call__(self, link_id: str) -> AuthInviteLinksLinkId:
        return AuthInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class AuthInviteLinksLinkId(Resource):
    async def redeem(self, *, body: wire.InviteLinkRedeem) -> wire.InviteLinkRedeemResult:
        from .api.tenancy import redeem_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, link_id=self._bindings["link_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def register(self, *, body: wire.InviteLinkRegister) -> wire.LoginOutput:
        from .api.auth import register_with_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, link_id=self._bindings["link_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class ThreadsThreadIdMemoriesName(Resource):
    async def delete(self, *, if_match: str) -> None:
        from .api.memories import remove_memory_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, name=self._bindings["name"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed

    async def update(self, *, body: wire.MemoryMountUpdate, if_match: str) -> wire.MemoryMount:
        from .api.memories import update_memory_mount as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, if_match=if_match, name=self._bindings["name"], thread_id=self._bindings["thread_id"]
                ),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class OrganizationsOrganizationIdInvitationsInvitationId(Resource):
    async def resend(self, *, if_match: str) -> wire.InvitationReceipt:
        from .api.tenancy import resend_organization_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    invitation_id=self._bindings["invitation_id"],
                    organization_id=self._bindings["organization_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def revoke(self, *, if_match: str) -> wire.Invitation:
        from .api.tenancy import revoke_organization_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    invitation_id=self._bindings["invitation_id"],
                    organization_id=self._bindings["organization_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class WorkspacesWorkspaceIdInvitationsInvitationId(Resource):
    async def resend(self, *, if_match: str) -> wire.InvitationReceipt:
        from .api.tenancy import resend_workspace_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    invitation_id=self._bindings["invitation_id"],
                    workspace_id=self._bindings["workspace_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed

    async def revoke(self, *, if_match: str) -> wire.Invitation:
        from .api.tenancy import revoke_workspace_invitation as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    invitation_id=self._bindings["invitation_id"],
                    workspace_id=self._bindings["workspace_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class OrganizationsOrganizationIdMembersUserId(Resource):
    @property
    def password_reset(self) -> OrganizationsOrganizationIdMembersUserIdPasswordReset:
        return OrganizationsOrganizationIdMembersUserIdPasswordReset(self._client, self._bindings)


class OrganizationsOrganizationIdMembersUserIdPasswordReset(Resource):
    async def create(self) -> wire.PasswordResetReceipt:
        from .api.tenancy import reset_member_password as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    organization_id=self._bindings["organization_id"], user_id=self._bindings["user_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class RunsRunIdMcpInputsRequestId(McpMethods):
    async def respond(self, *, body: wire.McpInputResponse) -> None:
        from .api.runs import respond_to_mcp_input as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body, request_id=self._bindings["request_id"], run_id=self._bindings["run_id"]
                ),
                endpoint._parse_response,
                (204,),
                True,
                "none",
            )
        ).parsed


class UsersMeLoginSessionsSessionId(Resource):
    async def delete(self) -> None:
        from .api.tenancy import revoke_login_session as endpoint

        return (
            await self._client._request(
                endpoint.build_request(session_id=self._bindings["session_id"]),
                endpoint._parse_response,
                (204,),
                False,
                "none",
            )
        ).parsed


class OrganizationsOrganizationIdInviteLinksLinkId(Resource):
    async def revoke(self, *, if_match: str) -> wire.InviteLink:
        from .api.tenancy import revoke_organization_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match,
                    link_id=self._bindings["link_id"],
                    organization_id=self._bindings["organization_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class UsersMeKeysKeyId(Resource):
    async def delete(self, *, if_match: str) -> wire.ApiKey:
        from .api.tenancy import revoke_user_key as endpoint

        return (
            await self._client._request(
                endpoint.build_request(if_match=if_match, key_id=self._bindings["key_id"]),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class WorkspacesWorkspaceIdInviteLinksLinkId(Resource):
    async def revoke(self, *, if_match: str) -> wire.InviteLink:
        from .api.tenancy import revoke_workspace_invite_link as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, link_id=self._bindings["link_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class WorkspacesWorkspaceIdKeysKeyId(Resource):
    async def delete(self, *, if_match: str) -> wire.ApiKey:
        from .api.tenancy import revoke_workspace_key as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    if_match=if_match, key_id=self._bindings["key_id"], workspace_id=self._bindings["workspace_id"]
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class EnvironmentsEgressCredentialsCredentialIdValue(Resource):
    async def replace(self, *, body: wire.CredentialRotation, if_match: str) -> wire.Credential:
        from .api.egress_credentials import rotate_egress_credential as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, credential_id=self._bindings["credential_id"]),
                endpoint._parse_response,
                (202,),
                True,
                "none",
            )
        ).parsed


class RunsRunIdImages(Resource):
    def __call__(self, image_id: str) -> RunsRunIdImagesImageId:
        return RunsRunIdImagesImageId(self._client, self._bind("image_id", image_id))


class RunsRunIdImagesImageId(Resource):
    async def get(self) -> File:
        from .api.runs import run_image as endpoint

        return (
            await self._client._request(
                endpoint.build_request(image_id=self._bindings["image_id"], run_id=self._bindings["run_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class TracesSearch(Resource):
    def list(
        self,
        *,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        skill_available: str | Omit | None = OMIT,
        skill_accessed: str | Omit | None = OMIT,
        attribute: builtins.list[str] | Omit = OMIT,
        started_after: datetime.datetime,
        started_before: datetime.datetime,
        order_by: wire.SearchTracesOrderBy | Omit = OMIT,
        direction: wire.SearchTracesDirection | Omit = OMIT,
        min_duration_seconds: float | str | Omit | None = OMIT,
        max_duration_seconds: float | str | Omit | None = OMIT,
        min_cost_usd: float | str | Omit | None = OMIT,
        max_cost_usd: float | str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.TraceSearchPage, wire.TraceSearchItem]:
        from .api.runs import search_traces as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        session_id=session_id,
                        thread_id=thread_id,
                        run_id=run_id,
                        agent_id=agent_id,
                        skill_available=skill_available,
                        skill_accessed=skill_accessed,
                        attribute=attribute,
                        started_after=started_after,
                        started_before=started_before,
                        order_by=order_by,
                        direction=direction,
                        min_duration_seconds=min_duration_seconds,
                        max_duration_seconds=max_duration_seconds,
                        min_cost_usd=min_cost_usd,
                        max_cost_usd=max_cost_usd,
                        limit=limit,
                        cursor=next_cursor,
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class EnvironmentsEnvironmentIdMetricsBinding(Resource):
    async def replace(self, *, body: wire.Selection, if_match: str) -> wire.EnvironmentView:
        from .api.environments import select_metrics_source as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class AuthSession(Resource):
    async def get(self) -> wire.SessionProfile:
        from .api.auth import session_profile as endpoint

        return (
            await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read")
        ).parsed


class EnvironmentsEnvironmentIdDebugHold(Resource):
    async def replace(self, *, body: wire.DebugHold, if_match: str) -> wire.EnvironmentView:
        from .api.environments import set_environment_debug_hold as endpoint

        return (
            await self._client._request(
                endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
                endpoint._parse_response,
                (200,),
                True,
                "none",
            )
        ).parsed


class WorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId(Resource):
    async def set_access(self, *, body: wire.ConnectionAccessUpdate) -> wire.ConnectionAccess:
        from .api.connections import set_service_account_connection_access as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    account_id=self._bindings["account_id"],
                    connection_id=self._bindings["connection_id"],
                    workspace_id=self._bindings["workspace_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class OrganizationsOrganizationIdAppPluginsAppId(Resource):
    async def replace(self, *, body: wire.AppUpdate, if_match: str) -> wire.AppPlugins:
        from .api.app_plugins import update_app_plugin as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    body=body,
                    if_match=if_match,
                    app_id=self._bindings["app_id"],
                    organization_id=self._bindings["organization_id"],
                ),
                endpoint._parse_response,
                (200,),
                False,
                "none",
            )
        ).parsed


class UsageAgents(Resource):
    def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.AgentUsagePage, wire.AgentUsage]:
        from .api.usage import usage_agents as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        start=start, end=end, principal_id=principal_id, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsageModels(Resource):
    def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> CursorPage[wire.ModelUsagePage, wire.ModelUsageGroup]:
        from .api.usage import usage_models as endpoint

        async def fetch(next_cursor: str | Omit | None):
            return (
                await self._client._request(
                    endpoint.build_request(
                        start=start, end=end, principal_id=principal_id, limit=limit, cursor=next_cursor
                    ),
                    endpoint._parse_response,
                    (200,),
                    True,
                    "safe_read",
                )
            ).parsed

        return CursorPage(fetch, cursor)


class UsageOverview(Resource):
    async def get(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        group_by: Omit | wire.UsageOverviewGroupByType0 | None = OMIT,
        metric: wire.UsageOverviewMetric | Omit = OMIT,
        timezone: str | Omit = OMIT,
    ) -> wire.UsageOverview:
        from .api.usage import usage_overview as endpoint

        return (
            await self._client._request(
                endpoint.build_request(
                    start=start, end=end, principal_id=principal_id, group_by=group_by, metric=metric, timezone=timezone
                ),
                endpoint._parse_response,
                (200,),
                True,
                "safe_read",
            )
        ).parsed


class RawServiceResources(Resource):
    async def health(self) -> RawResponse[wire.HealthResponseHealth | None]:
        from .api.default import health as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )

    async def ready(self) -> RawResponse[Any | None]:
        from .api.default import ready as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )

    @property
    def auth(self) -> RawAuth:
        return RawAuth(self._client, self._bindings)

    @property
    def environments(self) -> RawEnvironments:
        return RawEnvironments(self._client, self._bindings)

    @property
    def threads(self) -> RawThreads:
        return RawThreads(self._client, self._bindings)

    @property
    def memories(self) -> RawMemories:
        return RawMemories(self._client, self._bindings)

    @property
    def agents(self) -> RawAgents:
        return RawAgents(self._client, self._bindings)

    @property
    def schedules(self) -> RawSchedules:
        return RawSchedules(self._client, self._bindings)

    @property
    def skills(self) -> RawSkills:
        return RawSkills(self._client, self._bindings)

    @property
    def workspaces(self) -> RawWorkspaces:
        return RawWorkspaces(self._client, self._bindings)

    @property
    def browsers(self) -> RawBrowsers:
        return RawBrowsers(self._client, self._bindings)

    @property
    def connections(self) -> RawConnections:
        return RawConnections(self._client, self._bindings)

    @property
    def providers(self) -> RawProviders:
        return RawProviders(self._client, self._bindings)

    @property
    def runs(self) -> RawRuns:
        return RawRuns(self._client, self._bindings)

    @property
    def organizations(self) -> RawOrganizations:
        return RawOrganizations(self._client, self._bindings)

    @property
    def users(self) -> RawUsers:
        return RawUsers(self._client, self._bindings)

    @property
    def findings(self) -> RawFindings:
        return RawFindings(self._client, self._bindings)

    @property
    def usage(self) -> RawUsage:
        return RawUsage(self._client, self._bindings)

    @property
    def assets(self) -> RawAssets:
        return RawAssets(self._client, self._bindings)

    @property
    def budgets(self) -> RawBudgets:
        return RawBudgets(self._client, self._bindings)

    @property
    def connectors(self) -> RawConnectors:
        return RawConnectors(self._client, self._bindings)

    @property
    def metrics(self) -> RawMetrics:
        return RawMetrics(self._client, self._bindings)

    @property
    def models(self) -> RawModels:
        return RawModels(self._client, self._bindings)

    @property
    def realtime(self) -> RawRealtime:
        return RawRealtime(self._client, self._bindings)

    @property
    def secret_stores(self) -> RawSecretStores:
        return RawSecretStores(self._client, self._bindings)

    @property
    def sessions(self) -> RawSessions:
        return RawSessions(self._client, self._bindings)

    @property
    def subscriptions(self) -> RawSubscriptions:
        return RawSubscriptions(self._client, self._bindings)

    @property
    def traces(self) -> RawTraces:
        return RawTraces(self._client, self._bindings)


class RawAuth(Resource):
    async def bootstrap(self, *, body: wire.BootstrapInput) -> RawResponse[wire.LoginOutput]:
        from .api.auth import bootstrap_administrator as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200,), False, "none"
        )

    async def logout(self) -> RawResponse[Any | wire.LogoutRedirect]:
        from .api.auth import logout as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200, 204), False, "none"
        )

    async def login(self, *, body: wire.LoginInput) -> RawResponse[wire.LoginOutput]:
        from .api.auth import password_login as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200,), False, "none"
        )

    @property
    def invitations(self) -> RawAuthInvitations:
        return RawAuthInvitations(self._client, self._bindings)

    @property
    def configuration(self) -> RawAuthConfiguration:
        return RawAuthConfiguration(self._client, self._bindings)

    @property
    def email_change(self) -> RawAuthEmailChange:
        return RawAuthEmailChange(self._client, self._bindings)

    @property
    def password_reset(self) -> RawAuthPasswordReset:
        return RawAuthPasswordReset(self._client, self._bindings)

    @property
    def invite_links(self) -> RawAuthInviteLinks:
        return RawAuthInviteLinks(self._client, self._bindings)

    @property
    def session(self) -> RawAuthSession:
        return RawAuthSession(self._client, self._bindings)


class RawAuthInvitations(Resource):
    def __call__(self, invitation_id: str) -> RawAuthInvitationsInvitationId:
        return RawAuthInvitationsInvitationId(self._client, self._bind("invitation_id", invitation_id))


class RawAuthInvitationsInvitationId(Resource):
    async def accept(self, *, body: wire.InvitationAccept) -> RawResponse[wire.LoginOutput]:
        from .api.auth import accept as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, invitation_id=self._bindings["invitation_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawEnvironments(Resource):
    async def create(
        self, *, body: wire.ExternalTargetCreate | wire.InlineEnvironmentCreate | wire.ManagedEnvironmentCreate
    ) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import create_environment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        status: str | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.EnvironmentPage]:
        from .api.environments import list_environments as endpoint

        return await self._client._request(
            endpoint.build_request(status=status, app_id=app_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, environment_id: str) -> RawEnvironmentsEnvironmentId:
        return RawEnvironmentsEnvironmentId(self._client, self._bind("environment_id", environment_id))

    @property
    def clients(self) -> RawEnvironmentsClients:
        return RawEnvironmentsClients(self._client, self._bindings)

    @property
    def egress_credentials(self) -> RawEnvironmentsEgressCredentials:
        return RawEnvironmentsEgressCredentials(self._client, self._bindings)

    @property
    def templates(self) -> RawEnvironmentsTemplates:
        return RawEnvironmentsTemplates(self._client, self._bindings)


class RawEnvironmentsEnvironmentId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import delete_environment as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import get_environment as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def desktop_viewer(self, *, body: wire.OpenViewer) -> RawResponse[wire.DesktopViewer]:
        from .api.environments import open_desktop_viewer as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def retry_creation(self, *, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import retry_environment_creation as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def start(self, *, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import start_environment as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def stop(self, *, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import stop_environment as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def update(self, *, body: wire.EnvironmentUpdate, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import update_environment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def files(self) -> RawEnvironmentsEnvironmentIdFiles:
        return RawEnvironmentsEnvironmentIdFiles(self._client, self._bindings)

    @property
    def computer(self) -> RawEnvironmentsEnvironmentIdComputer:
        return RawEnvironmentsEnvironmentIdComputer(self._client, self._bindings)

    @property
    def metrics(self) -> RawEnvironmentsEnvironmentIdMetrics:
        return RawEnvironmentsEnvironmentIdMetrics(self._client, self._bindings)

    @property
    def desktop_control(self) -> RawEnvironmentsEnvironmentIdDesktopControl:
        return RawEnvironmentsEnvironmentIdDesktopControl(self._client, self._bindings)

    @property
    def creation(self) -> RawEnvironmentsEnvironmentIdCreation:
        return RawEnvironmentsEnvironmentIdCreation(self._client, self._bindings)

    @property
    def desktop_preview(self) -> RawEnvironmentsEnvironmentIdDesktopPreview:
        return RawEnvironmentsEnvironmentIdDesktopPreview(self._client, self._bindings)

    @property
    def kubernetes(self) -> RawEnvironmentsEnvironmentIdKubernetes:
        return RawEnvironmentsEnvironmentIdKubernetes(self._client, self._bindings)

    @property
    def credential_sessions(self) -> RawEnvironmentsEnvironmentIdCredentialSessions:
        return RawEnvironmentsEnvironmentIdCredentialSessions(self._client, self._bindings)

    @property
    def metrics_binding(self) -> RawEnvironmentsEnvironmentIdMetricsBinding:
        return RawEnvironmentsEnvironmentIdMetricsBinding(self._client, self._bindings)

    @property
    def debug_hold(self) -> RawEnvironmentsEnvironmentIdDebugHold:
        return RawEnvironmentsEnvironmentIdDebugHold(self._client, self._bindings)


class RawEnvironmentsEnvironmentIdFiles(Resource):
    async def access(
        self, *, body: wire.Browse | wire.Locate | wire.Read | wire.Write
    ) -> RawResponse[wire.Directory | wire.Document | wire.FileLocation]:
        from .api.environments import access_instance_files as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawThreads(Resource):
    async def create(self, *, body: wire.NewThread, idempotency_key: str) -> RawResponse[wire.SubmissionReceipt]:
        from .api.runs import create_thread as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    async def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        q: str | Omit | None = OMIT,
        event_target: bool | Omit = OMIT,
        session_id: str | Omit | None = OMIT,
        occurrence_id: str | Omit | None = OMIT,
        origin: builtins.list[wire.ListThreadsOriginType0Item] | Omit | None = OMIT,
        origin_run_id: str | Omit | None = OMIT,
        text_query: str | Omit | None = OMIT,
        label: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ThreadPage | wire.ThreadSummaryPage]:
        from .api.runs import list_threads as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                q=q,
                event_target=event_target,
                session_id=session_id,
                occurrence_id=occurrence_id,
                origin=origin,
                origin_run_id=origin_run_id,
                text_query=text_query,
                label=label,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, thread_id: str) -> RawThreadsThreadId:
        return RawThreadsThreadId(self._client, self._bind("thread_id", thread_id))


class RawThreadsThreadId(Resource):
    async def archive(self, *, if_match: str) -> RawResponse[wire.Thread]:
        from .api.runs import archive_thread as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.ThreadDetail]:
        from .api.runs import get_thread as endpoint

        return await self._client._request(
            endpoint.build_request(thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def stream(
        self,
        *,
        run: str | Omit | None = OMIT,
        position: str | Omit | None = OMIT,
        last_event_id: str | Omit | None = OMIT,
    ) -> AbstractAsyncContextManager[httpx.Response]:
        from .api.runs import thread_stream as endpoint

        return self._client._stream(
            endpoint.build_request(
                run=run, position=position, last_event_id=last_event_id, thread_id=self._bindings["thread_id"]
            ),
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ThreadUpdate, if_match: str) -> RawResponse[wire.Thread]:
        from .api.runs import update_thread as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def environments(self) -> RawThreadsThreadIdEnvironments:
        return RawThreadsThreadIdEnvironments(self._client, self._bindings)

    @property
    def memories(self) -> RawThreadsThreadIdMemories:
        return RawThreadsThreadIdMemories(self._client, self._bindings)

    @property
    def tool_executions(self) -> RawThreadsThreadIdToolExecutions:
        return RawThreadsThreadIdToolExecutions(self._client, self._bindings)

    @property
    def inbox(self) -> RawThreadsThreadIdInbox:
        return RawThreadsThreadIdInbox(self._client, self._bindings)

    @property
    def browsers(self) -> RawThreadsThreadIdBrowsers:
        return RawThreadsThreadIdBrowsers(self._client, self._bindings)

    @property
    def session_bindings(self) -> RawThreadsThreadIdSessionBindings:
        return RawThreadsThreadIdSessionBindings(self._client, self._bindings)

    @property
    def runs(self) -> RawThreadsThreadIdRuns:
        return RawThreadsThreadIdRuns(self._client, self._bindings)


class RawThreadsThreadIdEnvironments(Resource):
    async def create(self, *, body: wire.MountCreate, if_match: str) -> RawResponse[wire.MountView]:
        from .api.environments import add_environment_mount as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def list(self) -> RawResponse[wire.MountPage]:
        from .api.environments import list_environment_mounts as endpoint

        return await self._client._request(
            endpoint.build_request(thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, mount_name: str) -> RawThreadsThreadIdEnvironmentsMountName:
        return RawThreadsThreadIdEnvironmentsMountName(self._client, self._bind("mount_name", mount_name))


class RawThreadsThreadIdEnvironmentsMountName(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.environments import remove_environment_mount as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, mount_name=self._bindings["mount_name"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def update(self, *, body: wire.MountUpdate, if_match: str) -> RawResponse[wire.MountView]:
        from .api.environments import update_environment_mount as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body,
                if_match=if_match,
                mount_name=self._bindings["mount_name"],
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def files(self) -> RawThreadsThreadIdEnvironmentsMountNameFiles:
        return RawThreadsThreadIdEnvironmentsMountNameFiles(self._client, self._bindings)


class RawThreadsThreadIdEnvironmentsMountNameFiles(Resource):
    async def access(
        self, *, body: wire.Browse | wire.Locate | wire.Read | wire.Write
    ) -> RawResponse[wire.Directory | wire.Document | wire.FileLocation]:
        from .api.environments import access_mounted_files as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, mount_name=self._bindings["mount_name"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawThreadsThreadIdMemories(Resource):
    async def create(self, *, body: wire.MemoryMount, if_match: str) -> RawResponse[wire.MemoryMount]:
        from .api.memories import add_memory_mount as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def list(self) -> RawResponse[wire.MemoryMountPage]:
        from .api.memories import list_memory_mounts as endpoint

        return await self._client._request(
            endpoint.build_request(thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, name: str) -> RawThreadsThreadIdMemoriesName:
        return RawThreadsThreadIdMemoriesName(self._client, self._bind("name", name))


class RawMemories(Resource):
    async def create(self, *, body: wire.MemoryCreate) -> RawResponse[wire.Memory]:
        from .api.memories import create_memory as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        kind: wire.MemoryKind | Omit | None = OMIT,
        type_: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.MemoryPage]:
        from .api.memories import list_memories as endpoint

        return await self._client._request(
            endpoint.build_request(label=label, kind=kind, type_=type_, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, memory_id: str) -> RawMemoriesMemoryId:
        return RawMemoriesMemoryId(self._client, self._bind("memory_id", memory_id))

    @property
    def organizations(self) -> RawMemoriesOrganizations:
        return RawMemoriesOrganizations(self._client, self._bindings)

    @property
    def spaces(self) -> RawMemoriesSpaces:
        return RawMemoriesSpaces(self._client, self._bindings)

    @property
    def guidance_presets(self) -> RawMemoriesGuidancePresets:
        return RawMemoriesGuidancePresets(self._client, self._bindings)


class RawMemoriesMemoryId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.memories import delete_memory as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Memory]:
        from .api.memories import get_memory as endpoint

        return await self._client._request(
            endpoint.build_request(memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.MemoryUpdate, if_match: str) -> RawResponse[wire.Memory]:
        from .api.memories import update_memory as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def records(self) -> RawMemoriesMemoryIdRecords:
        return RawMemoriesMemoryIdRecords(self._client, self._bindings)

    @property
    def files(self) -> RawMemoriesMemoryIdFiles:
        return RawMemoriesMemoryIdFiles(self._client, self._bindings)

    @property
    def organization(self) -> RawMemoriesMemoryIdOrganization:
        return RawMemoriesMemoryIdOrganization(self._client, self._bindings)

    @property
    def revisions(self) -> RawMemoriesMemoryIdRevisions:
        return RawMemoriesMemoryIdRevisions(self._client, self._bindings)


class RawMemoriesMemoryIdRecords(Resource):
    async def create(self, *, body: wire.MemoryRecordText) -> RawResponse[wire.MemoryRecordView]:
        from .api.memories import add_record as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.MemoryRecordPage]:
        from .api.memories import list_records as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def search(self, *, body: wire.MemoryRecordSearch) -> RawResponse[wire.MemoryRecordPage]:
        from .api.memories import search_records as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )

    def __call__(self, record_id: str) -> RawMemoriesMemoryIdRecordsRecordId:
        return RawMemoriesMemoryIdRecordsRecordId(self._client, self._bind("record_id", record_id))


class RawMemoriesOrganizations(Resource):
    async def create(self, *, body: wire.OrganizationRequest) -> RawResponse[wire.MemoryOrganization]:
        from .api.memory_organizations import create_memory_organization as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (202,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.MemoryOrganizationPage]:
        from .api.memory_organizations import list_memory_organizations as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, organization_id: str) -> RawMemoriesOrganizationsOrganizationId:
        return RawMemoriesOrganizationsOrganizationId(self._client, self._bind("organization_id", organization_id))


class RawMemoriesOrganizationsOrganizationId(Resource):
    async def get(self) -> RawResponse[wire.MemoryOrganization]:
        from .api.memory_organizations import get_memory_organization as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def candidate(self) -> RawMemoriesOrganizationsOrganizationIdCandidate:
        return RawMemoriesOrganizationsOrganizationIdCandidate(self._client, self._bindings)


class RawMemoriesOrganizationsOrganizationIdCandidate(Resource):
    async def apply(self, *, body: wire.CandidateApply) -> RawResponse[wire.OrganizationCandidate]:
        from .api.memory_organizations import apply_organization_candidate as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def discard(self) -> RawResponse[wire.OrganizationCandidate]:
        from .api.memory_organizations import discard_organization_candidate as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.OrganizationCandidate]:
        from .api.memory_organizations import get_organization_candidate as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def diff(self) -> RawMemoriesOrganizationsOrganizationIdCandidateDiff:
        return RawMemoriesOrganizationsOrganizationIdCandidateDiff(self._client, self._bindings)

    @property
    def file(self) -> RawMemoriesOrganizationsOrganizationIdCandidateFile:
        return RawMemoriesOrganizationsOrganizationIdCandidateFile(self._client, self._bindings)

    @property
    def replacement(self) -> RawMemoriesOrganizationsOrganizationIdCandidateReplacement:
        return RawMemoriesOrganizationsOrganizationIdCandidateReplacement(self._client, self._bindings)


class RawEnvironmentsClients(Resource):
    async def connect(self, *, body: wire.ConnectionRequest) -> RawResponse[wire.Registered]:
        from .api.client_environments import connect_client_environment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "none"
        )

    async def create(self, *, body: wire.Registration) -> RawResponse[wire.Registered]:
        from .api.client_environments import register_client_environment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "none"
        )

    @property
    def pairings(self) -> RawEnvironmentsClientsPairings:
        return RawEnvironmentsClientsPairings(self._client, self._bindings)

    def __call__(self, environment_id: str) -> RawEnvironmentsClientsEnvironmentId:
        return RawEnvironmentsClientsEnvironmentId(self._client, self._bind("environment_id", environment_id))


class RawEnvironmentsClientsPairings(Resource):
    async def create(self) -> RawResponse[wire.PairingCreated]:
        from .api.client_environments import create_client_pairing as endpoint

        return await self._client._request(endpoint.build_request(), endpoint._parse_response, (201,), True, "none")

    def __call__(self, pairing_id: str) -> RawEnvironmentsClientsPairingsPairingId:
        return RawEnvironmentsClientsPairingsPairingId(self._client, self._bind("pairing_id", pairing_id))


class RawEnvironmentsClientsPairingsPairingId(Resource):
    async def approve(self, *, body: wire.PairingApproval) -> RawResponse[wire.Pairing]:
        from .api.client_environments import approve_client_pairing as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def cancel(self) -> RawResponse[wire.Pairing]:
        from .api.client_environments import cancel_client_pairing as endpoint

        return await self._client._request(
            endpoint.build_request(pairing_id=self._bindings["pairing_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def claim(self, *, body: wire.DeviceClaim, device_credential: str) -> RawResponse[wire.ClaimResult]:
        from .api.client_environments import claim_client_pairing as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
            device_credential=device_credential,
        )

    async def get(self) -> RawResponse[wire.Pairing]:
        from .api.client_environments import get_client_pairing as endpoint

        return await self._client._request(
            endpoint.build_request(pairing_id=self._bindings["pairing_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def recognize(self, *, body: wire.Recognition, device_credential: str) -> RawResponse[wire.Pairing]:
        from .api.client_environments import recognize_client_pairing as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, pairing_id=self._bindings["pairing_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
            device_credential=device_credential,
        )


class RawAgents(Resource):
    async def create(self, *, body: wire.AgentCreate) -> RawResponse[wire.Agent]:
        from .api.agents import create_agent as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        archived: bool | Omit | None = OMIT,
        source: wire.AgentSource | Omit | None = OMIT,
        preset_kind: wire.PresetKind | Omit | None = OMIT,
        skill_id: str | Omit | None = OMIT,
        skill_revision_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.AgentPage]:
        from .api.agents import list_agents as endpoint

        return await self._client._request(
            endpoint.build_request(
                label=label,
                q=q,
                archived=archived,
                source=source,
                preset_kind=preset_kind,
                skill_id=skill_id,
                skill_revision_id=skill_revision_id,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def prepare_composer(self) -> RawResponse[wire.Agent]:
        from .api.agents import prepare_composer as endpoint

        return await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "none")

    async def validate(self, *, body: wire.AgentValidate) -> RawResponse[None]:
        from .api.agents import validate_agent as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), True, "safe_repeat_post"
        )

    def __call__(self, agent_id: str) -> RawAgentsAgentId:
        return RawAgentsAgentId(self._client, self._bind("agent_id", agent_id))

    @property
    def toolsets(self) -> RawAgentsToolsets:
        return RawAgentsToolsets(self._client, self._bindings)

    @property
    def plugins(self) -> RawAgentsPlugins:
        return RawAgentsPlugins(self._client, self._bindings)


class RawAgentsAgentId(Resource):
    async def archive(self, *, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import archive_agent as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def duplicate(self, *, body: wire.AgentDuplicate) -> RawResponse[wire.Agent]:
        from .api.agents import duplicate_agent as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Agent]:
        from .api.agents import get_agent as endpoint

        return await self._client._request(
            endpoint.build_request(agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def unarchive(self, *, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import unarchive_agent as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.AgentUpdate, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import update_agent as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def revisions(self) -> RawAgentsAgentIdRevisions:
        return RawAgentsAgentIdRevisions(self._client, self._bindings)

    @property
    def avatar(self) -> RawAgentsAgentIdAvatar:
        return RawAgentsAgentIdAvatar(self._client, self._bindings)


class RawSchedules(Resource):
    async def create(self, *, body: wire.ScheduleCreate, idempotency_key: str) -> RawResponse[wire.Schedule]:
        from .api.schedules import create_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    async def list(
        self,
        *,
        limit: int | Omit = OMIT,
        app_id: str | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
        state: wire.ScheduleState | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        label: builtins.list[str] | Omit = OMIT,
        q: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SchedulePage]:
        from .api.schedules import list_schedules as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                app_id=app_id,
                cursor=cursor,
                state=state,
                agent_id=agent_id,
                principal_id=principal_id,
                label=label,
                q=q,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, schedule_id: str) -> RawSchedulesScheduleId:
        return RawSchedulesScheduleId(self._client, self._bind("schedule_id", schedule_id))

    @property
    def preview(self) -> RawSchedulesPreview:
        return RawSchedulesPreview(self._client, self._bindings)


class RawSchedulesScheduleId(Resource):
    async def archive(self, *, if_match: str) -> RawResponse[wire.Schedule]:
        from .api.schedules import archive_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def dispatch(
        self, *, body: wire.ScheduleCommand, idempotency_key: str, if_match: str
    ) -> RawResponse[wire.Occurrence]:
        from .api.schedules import dispatch_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, idempotency_key=idempotency_key, if_match=if_match, schedule_id=self._bindings["schedule_id"]
            ),
            endpoint._parse_response,
            (200, 202),
            True,
            "idempotent_keyed_post",
        )

    async def duplicate(self, *, body: wire.ScheduleDuplicate) -> RawResponse[wire.Schedule]:
        from .api.schedules import duplicate_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def enable(self, *, body: wire.ScheduleCommand, if_match: str) -> RawResponse[wire.Schedule]:
        from .api.schedules import enable_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Schedule]:
        from .api.schedules import get_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def pause(self, *, body: wire.ScheduleCommand, if_match: str) -> RawResponse[wire.Schedule]:
        from .api.schedules import pause_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ScheduleUpdate, if_match: str) -> RawResponse[wire.Schedule]:
        from .api.schedules import update_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def occurrences(self) -> RawSchedulesScheduleIdOccurrences:
        return RawSchedulesScheduleIdOccurrences(self._client, self._bindings)

    @property
    def status(self) -> RawSchedulesScheduleIdStatus:
        return RawSchedulesScheduleIdStatus(self._client, self._bindings)


class RawSkills(Resource):
    async def create(self, *, body: wire.SkillCreate) -> RawResponse[wire.Skill]:
        from .api.skills import create_skill as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        source: wire.ListSkillsSourceType0 | Omit | None = OMIT,
        archived: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SkillPage]:
        from .api.skills import list_skills as endpoint

        return await self._client._request(
            endpoint.build_request(label=label, q=q, source=source, archived=archived, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def validate(self, *, body: wire.SkillValidate) -> RawResponse[wire.SkillManifest]:
        from .api.skills import validate_skill as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
        )

    def __call__(self, skill_id: str) -> RawSkillsSkillId:
        return RawSkillsSkillId(self._client, self._bind("skill_id", skill_id))

    @property
    def builtin(self) -> RawSkillsBuiltin:
        return RawSkillsBuiltin(self._client, self._bindings)


class RawSkillsSkillId(Resource):
    async def archive(self, *, if_match: str) -> RawResponse[wire.Skill]:
        from .api.skills import archive_skill as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def duplicate(self, *, body: wire.SkillDuplicate) -> RawResponse[wire.Skill]:
        from .api.skills import duplicate_skill as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Skill]:
        from .api.skills import get_skill as endpoint

        return await self._client._request(
            endpoint.build_request(skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def unarchive(self, *, if_match: str) -> RawResponse[wire.Skill]:
        from .api.skills import unarchive_skill as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.SkillUpdate, if_match: str) -> RawResponse[wire.Skill]:
        from .api.skills import update_skill as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def revisions(self) -> RawSkillsSkillIdRevisions:
        return RawSkillsSkillIdRevisions(self._client, self._bindings)


class RawWorkspaces(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.WorkspacePage]:
        from .api.tenancy import list_workspaces as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), False, "safe_read"
        )

    def __call__(self, workspace_id: str) -> RawWorkspacesWorkspaceId:
        return RawWorkspacesWorkspaceId(self._client, self._bind("workspace_id", workspace_id))


class RawWorkspacesWorkspaceId(Resource):
    async def archive(self, *, if_match: str) -> RawResponse[wire.Workspace]:
        from .api.tenancy import archive_workspace as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def get(self) -> RawResponse[wire.Workspace]:
        from .api.tenancy import get_workspace as endpoint

        return await self._client._request(
            endpoint.build_request(workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def update(self, *, body: wire.WorkspaceUpdate, if_match: str) -> RawResponse[wire.Workspace]:
        from .api.tenancy import update_workspace as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    @property
    def grants(self) -> RawWorkspacesWorkspaceIdGrants:
        return RawWorkspacesWorkspaceIdGrants(self._client, self._bindings)

    @property
    def service_accounts(self) -> RawWorkspacesWorkspaceIdServiceAccounts:
        return RawWorkspacesWorkspaceIdServiceAccounts(self._client, self._bindings)

    @property
    def invitations(self) -> RawWorkspacesWorkspaceIdInvitations:
        return RawWorkspacesWorkspaceIdInvitations(self._client, self._bindings)

    @property
    def invite_links(self) -> RawWorkspacesWorkspaceIdInviteLinks:
        return RawWorkspacesWorkspaceIdInviteLinks(self._client, self._bindings)

    @property
    def icon(self) -> RawWorkspacesWorkspaceIdIcon:
        return RawWorkspacesWorkspaceIdIcon(self._client, self._bindings)

    @property
    def audit_events(self) -> RawWorkspacesWorkspaceIdAuditEvents:
        return RawWorkspacesWorkspaceIdAuditEvents(self._client, self._bindings)

    @property
    def keys(self) -> RawWorkspacesWorkspaceIdKeys:
        return RawWorkspacesWorkspaceIdKeys(self._client, self._bindings)


class RawBrowsers(Resource):
    async def attach(self, *, body: wire.BrowserAttach) -> RawResponse[wire.Browser]:
        from .api.browsers import attach_browser as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def create(self, *, body: wire.BrowserCreate) -> RawResponse[wire.Browser]:
        from .api.browsers import create_browser as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, app_id: str | Omit | None = OMIT
    ) -> RawResponse[wire.BrowserPage]:
        from .api.browsers import list_browsers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, app_id=app_id),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, browser_id: str) -> RawBrowsersBrowserId:
        return RawBrowsersBrowserId(self._client, self._bind("browser_id", browser_id))


class RawAuthConfiguration(Resource):
    async def get(self) -> RawResponse[wire.AuthConfiguration]:
        from .api.auth import auth_configuration as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )


class RawConnections(Resource):
    async def create(self, *, body: wire.ConnectionCreate) -> RawResponse[wire.Connection]:
        from .api.connections import create_connection as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        archive_view: wire.ListConnectionsArchiveView | Omit = OMIT,
    ) -> RawResponse[wire.ConnectionPage]:
        from .api.connections import list_connections as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, archive_view=archive_view),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, connection_id: str) -> RawConnectionsConnectionId:
        return RawConnectionsConnectionId(self._client, self._bind("connection_id", connection_id))

    @property
    def callback(self) -> RawConnectionsCallback:
        return RawConnectionsCallback(self._client, self._bindings)

    @property
    def redirect_uri(self) -> RawConnectionsRedirectUri:
        return RawConnectionsRedirectUri(self._client, self._bindings)

    @property
    def mcp_servers(self) -> RawConnectionsMcpServers:
        return RawConnectionsMcpServers(self._client, self._bindings)


class RawConnectionsConnectionId(Resource):
    async def authorize(
        self, *, body: wire.AuthorizationRequest, if_match: str
    ) -> RawResponse[wire.AuthorizationResult]:
        from .api.connections import authorize_connection as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Connection]:
        from .api.connections import get_connection as endpoint

        return await self._client._request(
            endpoint.build_request(connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def revoke(self, *, if_match: str) -> RawResponse[wire.RevokedConnection]:
        from .api.connections import revoke_connection as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def test(self) -> RawResponse[wire.ConnectionTest]:
        from .api.connections import test_connection as endpoint

        return await self._client._request(
            endpoint.build_request(connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ConnectionUpdate, if_match: str) -> RawResponse[wire.Connection]:
        from .api.connections import update_connection as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def tools(self) -> RawConnectionsConnectionIdTools:
        return RawConnectionsConnectionIdTools(self._client, self._bindings)


class RawProviders(Resource):
    @property
    def models(self) -> RawProvidersModels:
        return RawProvidersModels(self._client, self._bindings)

    @property
    def cloudflare_deployments(self) -> RawProvidersCloudflareDeployments:
        return RawProvidersCloudflareDeployments(self._client, self._bindings)

    @property
    def connectors(self) -> RawProvidersConnectors:
        return RawProvidersConnectors(self._client, self._bindings)

    @property
    def browsers(self) -> RawProvidersBrowsers:
        return RawProvidersBrowsers(self._client, self._bindings)

    @property
    def environments(self) -> RawProvidersEnvironments:
        return RawProvidersEnvironments(self._client, self._bindings)

    @property
    def memories(self) -> RawProvidersMemories:
        return RawProvidersMemories(self._client, self._bindings)

    @property
    def web(self) -> RawProvidersWeb:
        return RawProvidersWeb(self._client, self._bindings)

    @property
    def types(self) -> RawProvidersTypes:
        return RawProvidersTypes(self._client, self._bindings)


class RawProvidersModels(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_model_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_model_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, provider_id: str) -> RawProvidersModelsProviderId:
        return RawProvidersModelsProviderId(self._client, self._bind("provider_id", provider_id))


class RawProvidersModelsProviderId(Resource):
    async def authorize(self, *, body: wire.ProviderAuthorizationRequest) -> RawResponse[wire.AuthorizationStart]:
        from .api.providers import authorize_model as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_model_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_model_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def catalog_pricing(
        self, *, model_name: str, model_api: str | Omit | None = OMIT
    ) -> RawResponse[wire.ModelPricing]:
        from .api.models import preview_model_catalog_pricing as endpoint

        return await self._client._request(
            endpoint.build_request(
                model_name=model_name, model_api=model_api, provider_id=self._bindings["provider_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_model_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_model_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def authorization(self) -> RawProvidersModelsProviderIdAuthorization:
        return RawProvidersModelsProviderIdAuthorization(self._client, self._bindings)

    @property
    def models(self) -> RawProvidersModelsProviderIdModels:
        return RawProvidersModelsProviderIdModels(self._client, self._bindings)


class RawBrowsersBrowserId(Resource):
    async def viewer(self) -> RawResponse[wire.BrowserViewer]:
        from .api.browsers import browser_viewer as endpoint

        return await self._client._request(
            endpoint.build_request(browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def change_geometry(self, *, body: wire.GeometryChange) -> RawResponse[wire.GeometryResult]:
        from .api.browsers import change_browser_geometry as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Browser]:
        from .api.browsers import get_browser as endpoint

        return await self._client._request(
            endpoint.build_request(browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def handback(self, *, if_match: str) -> RawResponse[wire.Browser]:
        from .api.browsers import handback_browser as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def prepare(self) -> RawResponse[wire.Browser]:
        from .api.browsers import prepare_browser as endpoint

        return await self._client._request(
            endpoint.build_request(browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def release(self, *, if_match: str) -> RawResponse[wire.Browser]:
        from .api.browsers import release_browser as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def renew(self, *, body: wire.RenewControl) -> RawResponse[wire.Browser]:
        from .api.browsers import renew_browser_control as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def stop(self, *, if_match: str) -> RawResponse[wire.Browser]:
        from .api.browsers import stop_browser as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def takeover(
        self, *, body: wire.BrowserTakeover | Omit | None = OMIT, if_match: str
    ) -> RawResponse[wire.Browser]:
        from .api.browsers import takeover_browser as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, browser_id=self._bindings["browser_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawRuns(Resource):
    async def list(
        self,
        *,
        text_query: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        status: wire.ListRunsStatusType0 | Omit | None = OMIT,
        created_after: datetime.datetime | Omit | None = OMIT,
        created_before: datetime.datetime | Omit | None = OMIT,
        sealed_after: datetime.datetime | Omit | None = OMIT,
        sealed_before: datetime.datetime | Omit | None = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.RunPage]:
        from .api.runs import list_runs as endpoint

        return await self._client._request(
            endpoint.build_request(
                text_query=text_query,
                agent_id=agent_id,
                session_id=session_id,
                thread_id=thread_id,
                principal_id=principal_id,
                status=status,
                created_after=created_after,
                created_before=created_before,
                sealed_after=sealed_after,
                sealed_before=sealed_before,
                agent_revision_id=agent_revision_id,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def summarize(
        self,
        *,
        sealed_after: datetime.datetime,
        sealed_before: datetime.datetime | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        agent_revision_id: str | Omit | None = OMIT,
        session_ids: builtins.list[str] | Omit = OMIT,
    ) -> RawResponse[wire.RunSummary]:
        from .api.runs import summarize_runs as endpoint

        return await self._client._request(
            endpoint.build_request(
                sealed_after=sealed_after,
                sealed_before=sealed_before,
                agent_id=agent_id,
                agent_revision_id=agent_revision_id,
                session_ids=session_ids,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, run_id: str) -> RawRunsRunId:
        return RawRunsRunId(self._client, self._bind("run_id", run_id))


class RawRunsRunId(Resource):
    async def cancel(self) -> RawResponse[wire.Run]:
        from .api.runs import cancel_run as endpoint

        return await self._client._request(
            endpoint.build_request(run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )

    async def fork(self, *, body: wire.Fork, idempotency_key: str) -> RawResponse[wire.SubmissionReceipt]:
        from .api.runs import fork_run as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key, run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    async def get(
        self,
        *,
        view: wire.ReadView | Omit = wire.ReadView.DETAILED,
        section: wire.GetRunSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.Run | wire.RunCompact | wire.TextRead]:
        from .api.runs import get_run as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def resume(self, *, body: wire.Resume, idempotency_key: str) -> RawResponse[wire.Run]:
        from .api.runs import resume_run as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key, run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    async def update(self, *, body: wire.RunLabels, if_match: str) -> RawResponse[wire.Run]:
        from .api.runs import update_run as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def apps(self) -> RawRunsRunIdApps:
        return RawRunsRunIdApps(self._client, self._bindings)

    @property
    def agent(self) -> RawRunsRunIdAgent:
        return RawRunsRunIdAgent(self._client, self._bindings)

    @property
    def attempts(self) -> RawRunsRunIdAttempts:
        return RawRunsRunIdAttempts(self._client, self._bindings)

    @property
    def contents(self) -> RawRunsRunIdContents:
        return RawRunsRunIdContents(self._client, self._bindings)

    @property
    def lineage(self) -> RawRunsRunIdLineage:
        return RawRunsRunIdLineage(self._client, self._bindings)

    @property
    def mcp_inputs(self) -> RawRunsRunIdMcpInputs:
        return RawRunsRunIdMcpInputs(self._client, self._bindings)

    @property
    def items(self) -> RawRunsRunIdItems:
        return RawRunsRunIdItems(self._client, self._bindings)

    @property
    def images(self) -> RawRunsRunIdImages:
        return RawRunsRunIdImages(self._client, self._bindings)


class RawRunsRunIdApps(Resource):
    def __call__(self, app_id: str) -> RawRunsRunIdAppsAppId:
        return RawRunsRunIdAppsAppId(self._client, self._bind("app_id", app_id))


class RawRunsRunIdAppsAppId(Resource):
    @property
    def tools(self) -> RawRunsRunIdAppsAppIdTools:
        return RawRunsRunIdAppsAppIdTools(self._client, self._bindings)

    @property
    def open(self) -> RawRunsRunIdAppsAppIdOpen:
        return RawRunsRunIdAppsAppIdOpen(self._client, self._bindings)

    @property
    def resources(self) -> RawRunsRunIdAppsAppIdResources:
        return RawRunsRunIdAppsAppIdResources(self._client, self._bindings)


class RawRunsRunIdAppsAppIdTools(Resource):
    async def call(self, *, body: wire.AppToolCall) -> RawResponse[wire.AppToolResult]:
        from .api.runs import call_run_app_tool as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersCloudflareDeployments(Resource):
    async def create(self, *, body: wire.DeploymentCreate) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import create_cloudflare_deployment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (202,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.DeploymentList]:
        from .api.cloudflare_deployments import list_cloudflare_deployments as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, deployment_id: str) -> RawProvidersCloudflareDeploymentsDeploymentId:
        return RawProvidersCloudflareDeploymentsDeploymentId(self._client, self._bind("deployment_id", deployment_id))


class RawProvidersCloudflareDeploymentsDeploymentId(Resource):
    async def cancel_upgrade(self, *, if_match: str) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import cancel_cloudflare_deployment_upgrade as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, deployment_id=self._bindings["deployment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import get_cloudflare_deployment as endpoint

        return await self._client._request(
            endpoint.build_request(deployment_id=self._bindings["deployment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def retire(self, *, if_match: str) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import retire_cloudflare_deployment as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, deployment_id=self._bindings["deployment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def retry(self, *, body: wire.DeploymentRetry, if_match: str) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import retry_cloudflare_deployment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, deployment_id=self._bindings["deployment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def upgrade(self, *, body: wire.DeploymentUpgrade, if_match: str) -> RawResponse[wire.Deployment]:
        from .api.cloudflare_deployments import upgrade_cloudflare_deployment as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, deployment_id=self._bindings["deployment_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )


class RawThreadsThreadIdToolExecutions(Resource):
    async def list(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        active: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        kind: wire.ExecutionKind | Omit | Literal["external", "mcp_task", "shell"] | None = OMIT,
    ) -> RawResponse[wire.ExecutionPage]:
        from .api.runs import list_tool_executions as endpoint

        return await self._client._request(
            endpoint.build_request(
                run_id=run_id,
                active=active,
                limit=limit,
                cursor=cursor,
                kind=wire.ExecutionKind(kind) if isinstance(kind, str) else kind,
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, execution_id: str) -> RawThreadsThreadIdToolExecutionsExecutionId:
        return RawThreadsThreadIdToolExecutionsExecutionId(self._client, self._bind("execution_id", execution_id))


class RawThreadsThreadIdToolExecutionsExecutionId(Resource):
    async def cancel(self) -> RawResponse[wire.ExecutionView]:
        from .api.runs import cancel_tool_execution as endpoint

        return await self._client._request(
            endpoint.build_request(execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "safe_repeat_post",
        )

    async def get(self) -> RawResponse[wire.ExecutionView]:
        from .api.runs import get_tool_execution as endpoint

        return await self._client._request(
            endpoint.build_request(execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def result(
        self, *, offset: int | Omit = OMIT, limit: int | Omit = OMIT, version: str | Omit | None = OMIT
    ) -> RawResponse[wire.TextRead]:
        from .api.runs import get_tool_execution_result as endpoint

        return await self._client._request(
            endpoint.build_request(
                offset=offset,
                limit=limit,
                version=version,
                execution_id=self._bindings["execution_id"],
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def observation(self) -> RawResponse[wire.ExecutionObservation]:
        from .api.runs import observe_tool_execution as endpoint

        return await self._client._request(
            endpoint.build_request(execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def respond(self, *, body: wire.FailedResponse | wire.SuccessfulResponse) -> RawResponse[wire.ExecutionView]:
        from .api.runs import respond_to_tool_execution as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, execution_id=self._bindings["execution_id"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )


class RawEnvironmentsClientsEnvironmentId(Resource):
    async def get(self) -> RawResponse[wire.ClientEnvironment]:
        from .api.client_environments import get_client_environment as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def revoke_credential(self, *, if_match: str) -> RawResponse[wire.Registered]:
        from .api.client_environments import revoke_client_environment_credential as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def rotate_credential(self, *, if_match: str) -> RawResponse[wire.Registered]:
        from .api.client_environments import rotate_client_environment_credential as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def status(self) -> RawEnvironmentsClientsEnvironmentIdStatus:
        return RawEnvironmentsClientsEnvironmentIdStatus(self._client, self._bindings)


class RawEnvironmentsClientsEnvironmentIdStatus(Resource):
    async def update(self, *, body: wire.StatusChange, if_match: str) -> RawResponse[wire.ClientEnvironment]:
        from .api.client_environments import change_client_environment_status as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawOrganizations(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.OrganizationPage]:
        from .api.tenancy import list_organizations as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), False, "safe_read"
        )

    def __call__(self, organization_id: str) -> RawOrganizationsOrganizationId:
        return RawOrganizationsOrganizationId(self._client, self._bind("organization_id", organization_id))


class RawOrganizationsOrganizationId(Resource):
    async def get(self) -> RawResponse[wire.Organization]:
        from .api.tenancy import get_organization as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def update(self, *, body: wire.OrganizationUpdate, if_match: str) -> RawResponse[wire.Organization]:
        from .api.tenancy import update_organization as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    @property
    def grants(self) -> RawOrganizationsOrganizationIdGrants:
        return RawOrganizationsOrganizationIdGrants(self._client, self._bindings)

    @property
    def invitations(self) -> RawOrganizationsOrganizationIdInvitations:
        return RawOrganizationsOrganizationIdInvitations(self._client, self._bindings)

    @property
    def invite_links(self) -> RawOrganizationsOrganizationIdInviteLinks:
        return RawOrganizationsOrganizationIdInviteLinks(self._client, self._bindings)

    @property
    def workspaces(self) -> RawOrganizationsOrganizationIdWorkspaces:
        return RawOrganizationsOrganizationIdWorkspaces(self._client, self._bindings)

    @property
    def icon(self) -> RawOrganizationsOrganizationIdIcon:
        return RawOrganizationsOrganizationIdIcon(self._client, self._bindings)

    @property
    def update_notices(self) -> RawOrganizationsOrganizationIdUpdateNotices:
        return RawOrganizationsOrganizationIdUpdateNotices(self._client, self._bindings)

    @property
    def app_plugins(self) -> RawOrganizationsOrganizationIdAppPlugins:
        return RawOrganizationsOrganizationIdAppPlugins(self._client, self._bindings)

    @property
    def members(self) -> RawOrganizationsOrganizationIdMembers:
        return RawOrganizationsOrganizationIdMembers(self._client, self._bindings)

    @property
    def audit_events(self) -> RawOrganizationsOrganizationIdAuditEvents:
        return RawOrganizationsOrganizationIdAuditEvents(self._client, self._bindings)


class RawOrganizationsOrganizationIdGrants(Resource):
    async def create(self, *, body: wire.GrantCreate) -> RawResponse[wire.GrantView]:
        from .api.tenancy import create_organization_grant as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.GrantPage]:
        from .api.tenancy import list_organization_grants as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, grant_id: str) -> RawOrganizationsOrganizationIdGrantsGrantId:
        return RawOrganizationsOrganizationIdGrantsGrantId(self._client, self._bind("grant_id", grant_id))


class RawOrganizationsOrganizationIdGrantsGrantId(Resource):
    async def update(self, *, body: wire.GrantUpdate) -> RawResponse[wire.GrantView]:
        from .api.tenancy import change_organization_grant as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, grant_id=self._bindings["grant_id"], organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def delete(self) -> RawResponse[None]:
        from .api.tenancy import delete_organization_grant as endpoint

        return await self._client._request(
            endpoint.build_request(
                grant_id=self._bindings["grant_id"], organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (204,),
            False,
            "none",
        )


class RawUsers(Resource):
    @property
    def me(self) -> RawUsersMe:
        return RawUsersMe(self._client, self._bindings)

    def __call__(self, user_id: str) -> RawUsersUserId:
        return RawUsersUserId(self._client, self._bind("user_id", user_id))


class RawUsersMe(Resource):
    async def password(self, *, body: wire.PasswordChange) -> RawResponse[None]:
        from .api.tenancy import change_password as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
        )

    async def disable(self, *, body: wire.AccountDisable) -> RawResponse[None]:
        from .api.tenancy import disable_account as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
        )

    async def get(self) -> RawResponse[wire.Profile]:
        from .api.tenancy import get_profile as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )

    async def update(self, *, body: wire.ProfileUpdate, if_match: str) -> RawResponse[wire.Profile]:
        from .api.tenancy import update_profile as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), False, "none"
        )

    @property
    def keys(self) -> RawUsersMeKeys:
        return RawUsersMeKeys(self._client, self._bindings)

    @property
    def avatar(self) -> RawUsersMeAvatar:
        return RawUsersMeAvatar(self._client, self._bindings)

    @property
    def audit_events(self) -> RawUsersMeAuditEvents:
        return RawUsersMeAuditEvents(self._client, self._bindings)

    @property
    def login_sessions(self) -> RawUsersMeLoginSessions:
        return RawUsersMeLoginSessions(self._client, self._bindings)


class RawWorkspacesWorkspaceIdGrants(Resource):
    async def create(self, *, body: wire.GrantCreate) -> RawResponse[wire.GrantView]:
        from .api.tenancy import create_workspace_grant as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.GrantPage]:
        from .api.tenancy import list_workspace_grants as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, grant_id: str) -> RawWorkspacesWorkspaceIdGrantsGrantId:
        return RawWorkspacesWorkspaceIdGrantsGrantId(self._client, self._bind("grant_id", grant_id))


class RawWorkspacesWorkspaceIdGrantsGrantId(Resource):
    async def update(self, *, body: wire.GrantUpdate) -> RawResponse[wire.GrantView]:
        from .api.tenancy import change_workspace_grant as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, grant_id=self._bindings["grant_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def delete(self) -> RawResponse[None]:
        from .api.tenancy import delete_workspace_grant as endpoint

        return await self._client._request(
            endpoint.build_request(grant_id=self._bindings["grant_id"], workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (204,),
            False,
            "none",
        )


class RawEnvironmentsEnvironmentIdComputer(Resource):
    async def check(self) -> RawResponse[wire.ComputerCheck]:
        from .api.environments import check_computer as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawAgentsAgentIdRevisions(Resource):
    async def create(self, *, body: wire.AgentRevisionCreate, if_match: str) -> RawResponse[wire.AgentRevision]:
        from .api.agents import create_agent_revision as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200, 201),
            True,
            "none",
        )

    async def list(
        self, *, view: wire.ReadView | Omit = OMIT, limit: int | Omit | None = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.AgentRevisionPage | wire.RevisionSummaryPage]:
        from .api.agents import list_agent_revisions as endpoint

        return await self._client._request(
            endpoint.build_request(view=view, limit=limit, cursor=cursor, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, revision_id: str) -> RawAgentsAgentIdRevisionsRevisionId:
        return RawAgentsAgentIdRevisionsRevisionId(self._client, self._bind("revision_id", revision_id))


class RawAgentsAgentIdRevisionsRevisionId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.ConfigSection | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.AgentRevision | wire.RevisionSummary | wire.TextRead]:
        from .api.agents import get_agent_revision as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                agent_id=self._bindings["agent_id"],
                revision_id=self._bindings["revision_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def set_default(self, *, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import set_default_agent_revision as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, agent_id=self._bindings["agent_id"], revision_id=self._bindings["revision_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def compare(self) -> RawAgentsAgentIdRevisionsRevisionIdCompare:
        return RawAgentsAgentIdRevisionsRevisionIdCompare(self._client, self._bindings)


class RawAgentsAgentIdRevisionsRevisionIdCompare(Resource):
    async def get(
        self,
        *,
        base_revision_id: str,
        section: wire.CompareAgentRevisionsSection | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.TextRead]:
        from .api.agents import compare_agent_revisions as endpoint

        return await self._client._request(
            endpoint.build_request(
                base_revision_id=base_revision_id,
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                agent_id=self._bindings["agent_id"],
                revision_id=self._bindings["revision_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawConnectionsCallback(Resource):
    async def get(
        self,
        *,
        state: str,
        code: str | Omit | None = OMIT,
        error: str | Omit | None = OMIT,
        iss: str | Omit | None = OMIT,
        session_uri: str | Omit | None = OMIT,
    ) -> RawResponse[Any | wire.CallbackOutcome]:
        from .api.connections import complete_authorization as endpoint

        return await self._client._request(
            endpoint.build_request(state=state, code=code, error=error, iss=iss, session_uri=session_uri),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawProvidersModelsProviderIdAuthorization(Resource):
    async def delete(self) -> RawResponse[wire.AuthorizationDisconnect]:
        from .api.providers import disconnect_model_authorization as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.AuthorizationStatus]:
        from .api.providers import model_authorization as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def callback(self) -> RawProvidersModelsProviderIdAuthorizationCallback:
        return RawProvidersModelsProviderIdAuthorizationCallback(self._client, self._bindings)


class RawProvidersModelsProviderIdAuthorizationCallback(Resource):
    async def create(self, *, body: wire.AuthorizationCallback) -> RawResponse[wire.AuthorizationStatus]:
        from .api.providers import complete_model_authorization as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersConnectors(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_connector_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_connector_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, provider_id: str) -> RawProvidersConnectorsProviderId:
        return RawProvidersConnectorsProviderId(self._client, self._bind("provider_id", provider_id))


class RawProvidersConnectorsProviderId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_connector_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_connector_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_connector_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_connector_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def event_webhook(self) -> RawProvidersConnectorsProviderIdEventWebhook:
        return RawProvidersConnectorsProviderIdEventWebhook(self._client, self._bindings)

    @property
    def apps(self) -> RawProvidersConnectorsProviderIdApps:
        return RawProvidersConnectorsProviderIdApps(self._client, self._bindings)


class RawProvidersConnectorsProviderIdEventWebhook(Resource):
    async def create(self, *, rotate: bool | Omit = OMIT, if_match: str) -> RawResponse[wire.Webhook]:
        from .api.connector_events import configure_connector_event_webhook as endpoint

        return await self._client._request(
            endpoint.build_request(rotate=rotate, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.connector_events import delete_connector_event_webhook as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Webhook]:
        from .api.connector_events import get_connector_event_webhook as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawFindings(Resource):
    async def create(self, *, body: wire.FindingCreate) -> RawResponse[wire.Finding]:
        from .api.findings import create_finding as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "safe_repeat_post"
        )

    async def list(
        self,
        *,
        agent_id: str | Omit | None = OMIT,
        category: wire.Category | Omit | None = OMIT,
        severity: wire.Severity | Omit | None = OMIT,
        assessment: wire.Assessment | Omit | None = OMIT,
        closed: bool | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.FindingPage]:
        from .api.findings import list_findings as endpoint

        return await self._client._request(
            endpoint.build_request(
                agent_id=agent_id,
                category=category,
                severity=severity,
                assessment=assessment,
                closed=closed,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def prepare_agent(self) -> RawResponse[wire.Agent]:
        from .api.findings import prepare_finding_agent as endpoint

        return await self._client._request(endpoint.build_request(), endpoint._parse_response, (200,), True, "none")

    @property
    def automation(self) -> RawFindingsAutomation:
        return RawFindingsAutomation(self._client, self._bindings)

    def __call__(self, finding_id: str) -> RawFindingsFindingId:
        return RawFindingsFindingId(self._client, self._bind("finding_id", finding_id))

    @property
    def analyses(self) -> RawFindingsAnalyses:
        return RawFindingsAnalyses(self._client, self._bindings)


class RawFindingsAutomation(Resource):
    async def update(self, *, body: wire.AutomationPolicy, if_match: str) -> RawResponse[wire.AutomationConfig]:
        from .api.findings import configure_finding_automation as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), True, "none"
        )

    async def get(self) -> RawResponse[wire.AutomationConfig]:
        from .api.findings import get_finding_automation as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def run_now(self, *, idempotency_key: str) -> RawResponse[wire.AutomationDispatch]:
        from .api.findings import run_finding_automation as endpoint

        return await self._client._request(
            endpoint.build_request(idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200,),
            True,
            "idempotent_keyed_post",
        )

    @property
    def status(self) -> RawFindingsAutomationStatus:
        return RawFindingsAutomationStatus(self._client, self._bindings)


class RawAuthEmailChange(Resource):
    async def confirm(self, *, body: wire.EmailChangeConfirm) -> RawResponse[None]:
        from .api.auth import confirm_email_change as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
        )


class RawAuthPasswordReset(Resource):
    async def confirm(self, *, body: wire.PasswordResetConfirm) -> RawResponse[None]:
        from .api.auth import confirm_password_reset as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
        )

    async def request(self, *, body: wire.PasswordReset) -> RawResponse[None]:
        from .api.auth import request_password_reset as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (204,), False, "none"
        )


class RawUsage(Resource):
    async def get(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        ingested_after: datetime.datetime | Omit | None = OMIT,
        ingested_before: datetime.datetime | Omit | None = OMIT,
    ) -> RawResponse[wire.UsageSummary]:
        from .api.usage import summarize_usage as endpoint

        return await self._client._request(
            endpoint.build_request(
                run_id=run_id,
                thread_id=thread_id,
                session_id=session_id,
                ingested_after=ingested_after,
                ingested_before=ingested_before,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def context(self) -> RawUsageContext:
        return RawUsageContext(self._client, self._bindings)

    @property
    def runs(self) -> RawUsageRuns:
        return RawUsageRuns(self._client, self._bindings)

    @property
    def sessions(self) -> RawUsageSessions:
        return RawUsageSessions(self._client, self._bindings)

    @property
    def members(self) -> RawUsageMembers:
        return RawUsageMembers(self._client, self._bindings)

    @property
    def records(self) -> RawUsageRecords:
        return RawUsageRecords(self._client, self._bindings)

    @property
    def agents(self) -> RawUsageAgents:
        return RawUsageAgents(self._client, self._bindings)

    @property
    def models(self) -> RawUsageModels:
        return RawUsageModels(self._client, self._bindings)

    @property
    def overview(self) -> RawUsageOverview:
        return RawUsageOverview(self._client, self._bindings)


class RawUsageContext(Resource):
    async def get(
        self,
        *,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        record_id: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ContextUsage | None]:
        from .api.usage import context_usage as endpoint

        return await self._client._request(
            endpoint.build_request(thread_id=thread_id, run_id=run_id, record_id=record_id),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawAssets(Resource):
    async def create(self, *, body: wire.AssetCreate) -> RawResponse[wire.Asset]:
        from .api.assets import create_asset as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200, 201), True, "safe_repeat_post"
        )

    async def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
        created_by_id: str | Omit | None = OMIT,
        source_kind: wire.ListAssetsSourceKindType0 | Omit | None = OMIT,
        status: wire.ListAssetsStatus | Omit = OMIT,
        order: wire.ListAssetsOrder | Omit = OMIT,
    ) -> RawResponse[wire.AssetPage]:
        from .api.assets import list_assets as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                cursor=cursor,
                query=query,
                created_by_id=created_by_id,
                source_kind=source_kind,
                status=status,
                order=order,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def uploads(self) -> RawAssetsUploads:
        return RawAssetsUploads(self._client, self._bindings)

    def __call__(self, asset_id: str) -> RawAssetsAssetId:
        return RawAssetsAssetId(self._client, self._bind("asset_id", asset_id))

    @property
    def storage(self) -> RawAssetsStorage:
        return RawAssetsStorage(self._client, self._bindings)


class RawProvidersBrowsers(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_browser_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_browser_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, provider_id: str) -> RawProvidersBrowsersProviderId:
        return RawProvidersBrowsersProviderId(self._client, self._bind("provider_id", provider_id))


class RawBudgets(Resource):
    async def create(self, *, body: wire.BudgetCreate) -> RawResponse[wire.Budget]:
        from .api.budgets import create_budget as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        scope: wire.BudgetScope | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.BudgetPage]:
        from .api.budgets import list_budgets as endpoint

        return await self._client._request(
            endpoint.build_request(
                scope=scope, agent_id=agent_id, principal_id=principal_id, limit=limit, cursor=cursor
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, budget_id: str) -> RawBudgetsBudgetId:
        return RawBudgetsBudgetId(self._client, self._bind("budget_id", budget_id))


class RawConnectors(Resource):
    @property
    def triggers(self) -> RawConnectorsTriggers:
        return RawConnectorsTriggers(self._client, self._bindings)

    @property
    def events(self) -> RawConnectorsEvents:
        return RawConnectorsEvents(self._client, self._bindings)


class RawConnectorsTriggers(Resource):
    async def create(self, *, body: wire.TriggerCreate, idempotency_key: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import create_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    async def list(
        self, *, connection_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.TriggerPage]:
        from .api.connector_events import list_connector_triggers as endpoint

        return await self._client._request(
            endpoint.build_request(connection_id=connection_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, trigger_id: str) -> RawConnectorsTriggersTriggerId:
        return RawConnectorsTriggersTriggerId(self._client, self._bind("trigger_id", trigger_id))


class RawMetrics(Resource):
    @property
    def dashboards(self) -> RawMetricsDashboards:
        return RawMetricsDashboards(self._client, self._bindings)

    @property
    def devices(self) -> RawMetricsDevices:
        return RawMetricsDevices(self._client, self._bindings)

    @property
    def data_sources(self) -> RawMetricsDataSources:
        return RawMetricsDataSources(self._client, self._bindings)


class RawMetricsDashboards(Resource):
    async def create(self, *, body: wire.DashboardCreate) -> RawResponse[wire.Dashboard]:
        from .api.metrics_dashboards import create_dashboard as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.DashboardPage]:
        from .api.metrics_dashboards import list_dashboards as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, dashboard_id: str) -> RawMetricsDashboardsDashboardId:
        return RawMetricsDashboardsDashboardId(self._client, self._bind("dashboard_id", dashboard_id))

    @property
    def preset(self) -> RawMetricsDashboardsPreset:
        return RawMetricsDashboardsPreset(self._client, self._bindings)


class RawMetricsDevices(Resource):
    async def create(self, *, body: wire.DeviceCreate) -> RawResponse[wire.DeviceCredential]:
        from .api.monitoring_devices import create_device as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.DevicePage]:
        from .api.monitoring_devices import list_devices as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, device_id: str) -> RawMetricsDevicesDeviceId:
        return RawMetricsDevicesDeviceId(self._client, self._bind("device_id", device_id))


class RawEnvironmentsEgressCredentials(Resource):
    async def create(self, *, body: wire.CredentialCreate) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import create_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, app_id: str | Omit | None = OMIT
    ) -> RawResponse[wire.CredentialPage]:
        from .api.egress_credentials import list_egress_credentials as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, app_id=app_id),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, credential_id: str) -> RawEnvironmentsEgressCredentialsCredentialId:
        return RawEnvironmentsEgressCredentialsCredentialId(self._client, self._bind("credential_id", credential_id))


class RawProvidersEnvironments(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_environment_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_environment_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def vercel_options(self, *, body: wire.VercelOptionsRequest) -> RawResponse[wire.VercelOptions]:
        from .api.providers import vercel_provider_options as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
        )

    def __call__(self, provider_id: str) -> RawProvidersEnvironmentsProviderId:
        return RawProvidersEnvironmentsProviderId(self._client, self._bind("provider_id", provider_id))


class RawEnvironmentsTemplates(Resource):
    async def create(self, *, body: wire.TemplateCreate) -> RawResponse[wire.Template]:
        from .api.environments import create_environment_template as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.TemplatePage]:
        from .api.environments import list_environment_templates as endpoint

        return await self._client._request(
            endpoint.build_request(label=label, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, template_id: str) -> RawEnvironmentsTemplatesTemplateId:
        return RawEnvironmentsTemplatesTemplateId(self._client, self._bind("template_id", template_id))


class RawMemoriesMemoryIdFiles(Resource):
    async def create(self, *, body: wire.MemoryFileCreate) -> RawResponse[wire.MemoryFile]:
        from .api.memories import create_file as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def list(
        self, *, prefix: str | Omit = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.MemoryFilePage]:
        from .api.memories import list_files as endpoint

        return await self._client._request(
            endpoint.build_request(prefix=prefix, limit=limit, cursor=cursor, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def move(self, *, body: wire.MemoryFileMove, if_match: str) -> RawResponse[wire.MemoryFile]:
        from .api.memories import move_file as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    def __call__(self, path: str) -> RawMemoriesMemoryIdFilesPath:
        return RawMemoriesMemoryIdFilesPath(self._client, self._bind("path", path))


class RawProvidersMemories(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_memory_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_memory_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, provider_id: str) -> RawProvidersMemoriesProviderId:
        return RawProvidersMemoriesProviderId(self._client, self._bind("provider_id", provider_id))


class RawMetricsDataSources(Resource):
    async def create(self, *, body: wire.DataSourceCreate) -> RawResponse[wire.DataSource]:
        from .api.metrics_data_sources import create_metrics_data_source as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.DataSourcePage]:
        from .api.metrics_data_sources import list_metrics_data_sources as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, source_id: str) -> RawMetricsDataSourcesSourceId:
        return RawMetricsDataSourcesSourceId(self._client, self._bind("source_id", source_id))

    @property
    def capabilities(self) -> RawMetricsDataSourcesCapabilities:
        return RawMetricsDataSourcesCapabilities(self._client, self._bindings)

    @property
    def deployment_preset(self) -> RawMetricsDataSourcesDeploymentPreset:
        return RawMetricsDataSourcesDeploymentPreset(self._client, self._bindings)


class RawModels(Resource):
    async def create(self, *, body: wire.ModelCreate) -> RawResponse[wire.Model]:
        from .api.models import create_model as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, include_pricing_status: bool | Omit = OMIT
    ) -> RawResponse[wire.ModelPage]:
        from .api.models import list_models as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, include_pricing_status=include_pricing_status),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, key: str) -> RawModelsKey:
        return RawModelsKey(self._client, self._bind("key", key))

    @property
    def media_defaults(self) -> RawModelsMediaDefaults:
        return RawModelsMediaDefaults(self._client, self._bindings)

    @property
    def catalog(self) -> RawModelsCatalog:
        return RawModelsCatalog(self._client, self._bindings)


class RawOrganizationsOrganizationIdInvitations(Resource):
    async def create(self, *, body: wire.InvitationCreate) -> RawResponse[wire.InvitationReceipt]:
        from .api.tenancy import create_organization_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.InvitationPage]:
        from .api.tenancy import list_organization_invitations as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, invitation_id: str) -> RawOrganizationsOrganizationIdInvitationsInvitationId:
        return RawOrganizationsOrganizationIdInvitationsInvitationId(
            self._client, self._bind("invitation_id", invitation_id)
        )


class RawOrganizationsOrganizationIdInviteLinks(Resource):
    async def create(self, *, body: wire.InviteLinkCreate) -> RawResponse[wire.InviteLinkReceipt]:
        from .api.tenancy import create_organization_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.InviteLinkPage]:
        from .api.tenancy import list_organization_invite_links as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, link_id: str) -> RawOrganizationsOrganizationIdInviteLinksLinkId:
        return RawOrganizationsOrganizationIdInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class RawRealtime(Resource):
    async def create_session(self, *, body: wire.RealtimeSessionCreate) -> RawResponse[wire.RealtimeSessionTicket]:
        from .api.realtime import create_realtime_session as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def availability(
        self,
        *,
        agent_id: str,
        agent_revision_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        fork_run_id: str | Omit | None = OMIT,
        model: str | Omit | None = OMIT,
    ) -> RawResponse[wire.RealtimeAvailability]:
        from .api.realtime import realtime_availability as endpoint

        return await self._client._request(
            endpoint.build_request(
                agent_id=agent_id,
                agent_revision_id=agent_revision_id,
                thread_id=thread_id,
                fork_run_id=fork_run_id,
                model=model,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSecretStores(Resource):
    async def create(self, *, body: wire.SecretStoreCreate) -> RawResponse[wire.SecretStore]:
        from .api.secret_stores import create_secret_store as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list_types(self) -> RawResponse[builtins.list[wire.SecretStoreType]]:
        from .api.secret_stores import list_secret_store_types as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SecretStorePage]:
        from .api.secret_stores import list_secret_stores as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, store_id: str) -> RawSecretStoresStoreId:
        return RawSecretStoresStoreId(self._client, self._bind("store_id", store_id))


class RawWorkspacesWorkspaceIdServiceAccounts(Resource):
    async def create(self, *, body: wire.ServiceAccountCreate) -> RawResponse[wire.ServiceAccount]:
        from .api.tenancy import create_service_account as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ServiceAccountPage]:
        from .api.tenancy import list_service_accounts as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, account_id: str) -> RawWorkspacesWorkspaceIdServiceAccountsAccountId:
        return RawWorkspacesWorkspaceIdServiceAccountsAccountId(self._client, self._bind("account_id", account_id))


class RawWorkspacesWorkspaceIdServiceAccountsAccountId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.ServiceAccount]:
        from .api.tenancy import delete_service_account as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, account_id=self._bindings["account_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def get(self) -> RawResponse[wire.ServiceAccount]:
        from .api.tenancy import get_service_account as endpoint

        return await self._client._request(
            endpoint.build_request(
                account_id=self._bindings["account_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def update(self, *, body: wire.ServiceAccountUpdate, if_match: str) -> RawResponse[wire.ServiceAccount]:
        from .api.tenancy import update_service_account as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body,
                if_match=if_match,
                account_id=self._bindings["account_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    @property
    def keys(self) -> RawWorkspacesWorkspaceIdServiceAccountsAccountIdKeys:
        return RawWorkspacesWorkspaceIdServiceAccountsAccountIdKeys(self._client, self._bindings)

    @property
    def connections(self) -> RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnections:
        return RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnections(self._client, self._bindings)


class RawWorkspacesWorkspaceIdServiceAccountsAccountIdKeys(Resource):
    async def create(self, *, body: wire.KeyCreate) -> RawResponse[wire.IssuedKey]:
        from .api.tenancy import create_service_account_key as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, account_id=self._bindings["account_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.ApiKeyPage]:
        from .api.tenancy import list_service_account_keys as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                cursor=cursor,
                account_id=self._bindings["account_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawSessions(Resource):
    async def create(self, *, body: wire.SessionCreate) -> RawResponse[wire.Session]:
        from .api.runs import create_session as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        title: str | Omit | None = OMIT,
        event_target: bool | Omit = OMIT,
        text_query: str | Omit | None = OMIT,
        q: str | Omit | None = OMIT,
        application: str | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        status: builtins.list[wire.RunStatus] | Omit = OMIT,
        trigger: builtins.list[wire.Trigger] | Omit = OMIT,
        updated_after: datetime.datetime | Omit | None = OMIT,
        updated_before: datetime.datetime | Omit | None = OMIT,
        label: builtins.list[str] | Omit = OMIT,
        sort: wire.ListSessionsSort | Omit = OMIT,
        direction: wire.ListSessionsDirection | Omit = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SessionPage | wire.SessionSummaryPage]:
        from .api.runs import list_sessions as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                title=title,
                event_target=event_target,
                text_query=text_query,
                q=q,
                application=application,
                app_id=app_id,
                agent_id=agent_id,
                status=status,
                trigger=trigger,
                updated_after=updated_after,
                updated_before=updated_before,
                label=label,
                sort=sort,
                direction=direction,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, session_id: str) -> RawSessionsSessionId:
        return RawSessionsSessionId(self._client, self._bind("session_id", session_id))


class RawSkillsSkillIdRevisions(Resource):
    async def create(self, *, body: wire.SkillRevisionCreate, if_match: str) -> RawResponse[wire.SkillRevision]:
        from .api.skills import create_skill_revision as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200, 201),
            True,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SkillRevisionPage]:
        from .api.skills import list_skill_revisions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, revision_id: str) -> RawSkillsSkillIdRevisionsRevisionId:
        return RawSkillsSkillIdRevisionsRevisionId(self._client, self._bind("revision_id", revision_id))


class RawMemoriesSpaces(Resource):
    async def create(self, *, body: wire.MemorySpaceCreate) -> RawResponse[wire.MemorySpace]:
        from .api.memory_spaces import create_space as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self,
        *,
        label: builtins.list[str] | Omit | None = OMIT,
        enabled: bool | Omit | None = OMIT,
        app_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.MemorySpacePage]:
        from .api.memory_spaces import list_spaces as endpoint

        return await self._client._request(
            endpoint.build_request(label=label, enabled=enabled, app_id=app_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, space_id: str) -> RawMemoriesSpacesSpaceId:
        return RawMemoriesSpacesSpaceId(self._client, self._bind("space_id", space_id))


class RawSubscriptions(Resource):
    async def create(self, *, body: wire.SubscriptionCreate) -> RawResponse[wire.CreatedSubscription]:
        from .api.subscriptions import create_subscription as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SubscriptionPage]:
        from .api.subscriptions import list_subscriptions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, subscription_id: str) -> RawSubscriptionsSubscriptionId:
        return RawSubscriptionsSubscriptionId(self._client, self._bind("subscription_id", subscription_id))


class RawAssetsUploads(Resource):
    async def create(self, *, body: wire.UploadCreate, idempotency_key: str) -> RawResponse[wire.Upload]:
        from .api.assets import create_upload as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )


class RawUsersMeKeys(Resource):
    async def create(self, *, body: wire.UserKeyCreate) -> RawResponse[wire.IssuedKey]:
        from .api.tenancy import create_user_key as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), False, "none"
        )

    async def list(
        self, *, workspace_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ApiKeyPage]:
        from .api.tenancy import list_user_keys as endpoint

        return await self._client._request(
            endpoint.build_request(workspace_id=workspace_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, key_id: str) -> RawUsersMeKeysKeyId:
        return RawUsersMeKeysKeyId(self._client, self._bind("key_id", key_id))


class RawProvidersWeb(Resource):
    async def create(self, *, body: wire.ProviderCreate) -> RawResponse[wire.Provider]:
        from .api.providers import create_web_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (201,), True, "none"
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ProviderPage]:
        from .api.providers import list_web_providers as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, provider_id: str) -> RawProvidersWebProviderId:
        return RawProvidersWebProviderId(self._client, self._bind("provider_id", provider_id))


class RawOrganizationsOrganizationIdWorkspaces(Resource):
    async def create(self, *, body: wire.WorkspaceCreate) -> RawResponse[wire.Workspace]:
        from .api.tenancy import create_workspace as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.WorkspacePage]:
        from .api.tenancy import list_organization_workspaces as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawWorkspacesWorkspaceIdInvitations(Resource):
    async def create(self, *, body: wire.InvitationCreate) -> RawResponse[wire.InvitationReceipt]:
        from .api.tenancy import create_workspace_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.InvitationPage]:
        from .api.tenancy import list_workspace_invitations as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, invitation_id: str) -> RawWorkspacesWorkspaceIdInvitationsInvitationId:
        return RawWorkspacesWorkspaceIdInvitationsInvitationId(self._client, self._bind("invitation_id", invitation_id))


class RawWorkspacesWorkspaceIdInviteLinks(Resource):
    async def create(self, *, body: wire.InviteLinkCreate) -> RawResponse[wire.InviteLinkReceipt]:
        from .api.tenancy import create_workspace_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (201,),
            False,
            "none",
        )

    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.InviteLinkPage]:
        from .api.tenancy import list_workspace_invite_links as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, link_id: str) -> RawWorkspacesWorkspaceIdInviteLinksLinkId:
        return RawWorkspacesWorkspaceIdInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class RawConnectionsConnectionIdTools(Resource):
    async def list(self) -> RawResponse[wire.ToolPage]:
        from .api.connections import list_connection_tools as endpoint

        return await self._client._request(
            endpoint.build_request(connection_id=self._bindings["connection_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def definitions(self) -> RawConnectionsConnectionIdToolsDefinitions:
        return RawConnectionsConnectionIdToolsDefinitions(self._client, self._bindings)

    def __call__(self, tool_name: str) -> RawConnectionsConnectionIdToolsToolName:
        return RawConnectionsConnectionIdToolsToolName(self._client, self._bind("tool_name", tool_name))

    @property
    def index(self) -> RawConnectionsConnectionIdToolsIndex:
        return RawConnectionsConnectionIdToolsIndex(self._client, self._bindings)


class RawConnectionsConnectionIdToolsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.Definitions | wire.TextRead]:
        from .api.connections import define_connection_tools as endpoint

        return await self._client._request(
            endpoint.build_request(
                name=name,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                connection_id=self._bindings["connection_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawProvidersConnectorsProviderIdApps(Resource):
    async def list(
        self,
        *,
        query: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        refresh: bool | Omit = OMIT,
    ) -> RawResponse[wire.ConnectorAppPage]:
        from .api.connections import list_connector_apps as endpoint

        return await self._client._request(
            endpoint.build_request(
                query=query, limit=limit, cursor=cursor, refresh=refresh, provider_id=self._bindings["provider_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, app: str) -> RawProvidersConnectorsProviderIdAppsApp:
        return RawProvidersConnectorsProviderIdAppsApp(self._client, self._bind("app", app))


class RawProvidersConnectorsProviderIdAppsApp(Resource):
    async def get(self) -> RawResponse[wire.ConnectorApp]:
        from .api.connections import get_connector_app as endpoint

        return await self._client._request(
            endpoint.build_request(app=self._bindings["app"], provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def actions(self) -> RawProvidersConnectorsProviderIdAppsAppActions:
        return RawProvidersConnectorsProviderIdAppsAppActions(self._client, self._bindings)

    @property
    def event_types(self) -> RawProvidersConnectorsProviderIdAppsAppEventTypes:
        return RawProvidersConnectorsProviderIdAppsAppEventTypes(self._client, self._bindings)


class RawProvidersConnectorsProviderIdAppsAppActions(Resource):
    async def list(self) -> RawResponse[wire.ConnectorActionPage]:
        from .api.connections import list_connector_actions as endpoint

        return await self._client._request(
            endpoint.build_request(app=self._bindings["app"], provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def definitions(self) -> RawProvidersConnectorsProviderIdAppsAppActionsDefinitions:
        return RawProvidersConnectorsProviderIdAppsAppActionsDefinitions(self._client, self._bindings)

    @property
    def index(self) -> RawProvidersConnectorsProviderIdAppsAppActionsIndex:
        return RawProvidersConnectorsProviderIdAppsAppActionsIndex(self._client, self._bindings)


class RawProvidersConnectorsProviderIdAppsAppActionsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.Definitions | wire.TextRead]:
        from .api.connections import define_connector_actions as endpoint

        return await self._client._request(
            endpoint.build_request(
                name=name,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                app=self._bindings["app"],
                provider_id=self._bindings["provider_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawAgentsToolsets(Resource):
    async def list(
        self, *, connection_ids: builtins.list[str] | Omit | None = OMIT
    ) -> RawResponse[wire.ToolsetCatalog]:
        from .api.agents import list_toolsets as endpoint

        return await self._client._request(
            endpoint.build_request(connection_ids=connection_ids), endpoint._parse_response, (200,), True, "safe_read"
        )

    @property
    def definitions(self) -> RawAgentsToolsetsDefinitions:
        return RawAgentsToolsetsDefinitions(self._client, self._bindings)

    @property
    def index(self) -> RawAgentsToolsetsIndex:
        return RawAgentsToolsetsIndex(self._client, self._bindings)


class RawAgentsToolsetsDefinitions(Resource):
    async def get(
        self,
        *,
        name: list[str],
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.Definitions | wire.TextRead]:
        from .api.agents import define_toolsets as endpoint

        return await self._client._request(
            endpoint.build_request(name=name, offset=offset, limit=limit, version=version, query=query),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawAgentsAgentIdAvatar(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import delete_agent_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[File]:
        from .api.agents import get_agent_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def replace(self, *, body: File, if_match: str) -> RawResponse[wire.Agent]:
        from .api.agents import put_agent_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, agent_id=self._bindings["agent_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersBrowsersProviderId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_browser_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_browser_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_browser_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_browser_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawBudgetsBudgetId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.budgets import delete_budget as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, budget_id=self._bindings["budget_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Budget]:
        from .api.budgets import get_budget as endpoint

        return await self._client._request(
            endpoint.build_request(budget_id=self._bindings["budget_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def reset(self, *, if_match: str) -> RawResponse[wire.Budget]:
        from .api.budgets import reset_budget as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, budget_id=self._bindings["budget_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.BudgetUpdate, if_match: str) -> RawResponse[wire.Budget]:
        from .api.budgets import update_budget as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, budget_id=self._bindings["budget_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawMetricsDashboardsDashboardId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.metrics_dashboards import delete_dashboard as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, dashboard_id=self._bindings["dashboard_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Dashboard]:
        from .api.metrics_dashboards import get_dashboard as endpoint

        return await self._client._request(
            endpoint.build_request(dashboard_id=self._bindings["dashboard_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.DashboardUpdate, if_match: str) -> RawResponse[wire.Dashboard]:
        from .api.metrics_dashboards import update_dashboard as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, dashboard_id=self._bindings["dashboard_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawMetricsDevicesDeviceId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.monitoring_devices import delete_device as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, device_id=self._bindings["device_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Device]:
        from .api.monitoring_devices import get_device as endpoint

        return await self._client._request(
            endpoint.build_request(device_id=self._bindings["device_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def rotate_credential(self, *, if_match: str) -> RawResponse[wire.DeviceCredential]:
        from .api.monitoring_devices import rotate_device_credential as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, device_id=self._bindings["device_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.DeviceUpdate, if_match: str) -> RawResponse[wire.Device]:
        from .api.monitoring_devices import update_device as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, device_id=self._bindings["device_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def metrics(self) -> RawMetricsDevicesDeviceIdMetrics:
        return RawMetricsDevicesDeviceIdMetrics(self._client, self._bindings)


class RawProvidersEnvironmentsProviderId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_environment_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_environment_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_environment_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_environment_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def references(self) -> RawProvidersEnvironmentsProviderIdReferences:
        return RawProvidersEnvironmentsProviderIdReferences(self._client, self._bindings)


class RawMemoriesMemoryIdFilesPath(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.memories import delete_file as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, memory_id=self._bindings["memory_id"], path=self._bindings["path"]
            ),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def read(self) -> RawResponse[wire.MemoryFile]:
        from .api.memories import read_file as endpoint

        return await self._client._request(
            endpoint.build_request(memory_id=self._bindings["memory_id"], path=self._bindings["path"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def replace(self, *, body: wire.MemoryFileReplace, if_match: str) -> RawResponse[wire.MemoryFile]:
        from .api.memories import replace_file as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, if_match=if_match, memory_id=self._bindings["memory_id"], path=self._bindings["path"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersMemoriesProviderId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_memory_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_memory_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_memory_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_memory_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawMetricsDataSourcesSourceId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.metrics_data_sources import delete_metrics_data_source as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, source_id=self._bindings["source_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.DataSource]:
        from .api.metrics_data_sources import get_metrics_data_source as endpoint

        return await self._client._request(
            endpoint.build_request(source_id=self._bindings["source_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def query(self, *, body: wire.InstantQuery | wire.RangeQuery) -> RawResponse[wire.QueryResult]:
        from .api.metrics_data_sources import query_metrics_data_source as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, source_id=self._bindings["source_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )

    async def update(self, *, body: wire.DataSourceUpdate, if_match: str) -> RawResponse[wire.DataSource]:
        from .api.metrics_data_sources import update_metrics_data_source as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, source_id=self._bindings["source_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawOrganizationsOrganizationIdIcon(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.Organization]:
        from .api.tenancy import delete_organization_icon as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def get(self) -> RawResponse[File]:
        from .api.tenancy import get_organization_icon as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def replace(self, *, body: File, if_match: str) -> RawResponse[wire.Organization]:
        from .api.tenancy import put_organization_icon as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawMemoriesMemoryIdRecordsRecordId(Resource):
    async def delete(self) -> RawResponse[None]:
        from .api.memories import delete_record as endpoint

        return await self._client._request(
            endpoint.build_request(memory_id=self._bindings["memory_id"], record_id=self._bindings["record_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def replace(self, *, body: wire.MemoryRecordText) -> RawResponse[wire.MemoryRecordView]:
        from .api.memories import update_record as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, memory_id=self._bindings["memory_id"], record_id=self._bindings["record_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawSecretStoresStoreId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.secret_stores import delete_secret_store as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, store_id=self._bindings["store_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.SecretStore]:
        from .api.secret_stores import get_secret_store as endpoint

        return await self._client._request(
            endpoint.build_request(store_id=self._bindings["store_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[None]:
        from .api.secret_stores import test_secret_store as endpoint

        return await self._client._request(
            endpoint.build_request(store_id=self._bindings["store_id"]), endpoint._parse_response, (204,), True, "none"
        )

    async def update(self, *, body: wire.SecretStoreUpdate, if_match: str) -> RawResponse[wire.SecretStore]:
        from .api.secret_stores import update_secret_store as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, store_id=self._bindings["store_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawMemoriesSpacesSpaceId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.memory_spaces import delete_space as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.MemorySpace]:
        from .api.memory_spaces import get_space as endpoint

        return await self._client._request(
            endpoint.build_request(space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.MemorySpaceUpdate, if_match: str) -> RawResponse[wire.MemorySpace]:
        from .api.memory_spaces import update_space as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def organization(self) -> RawMemoriesSpacesSpaceIdOrganization:
        return RawMemoriesSpacesSpaceIdOrganization(self._client, self._bindings)

    @property
    def organizations(self) -> RawMemoriesSpacesSpaceIdOrganizations:
        return RawMemoriesSpacesSpaceIdOrganizations(self._client, self._bindings)

    @property
    def sessions(self) -> RawMemoriesSpacesSpaceIdSessions:
        return RawMemoriesSpacesSpaceIdSessions(self._client, self._bindings)


class RawSubscriptionsSubscriptionId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.subscriptions import delete_subscription as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, subscription_id=self._bindings["subscription_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Subscription]:
        from .api.subscriptions import get_subscription as endpoint

        return await self._client._request(
            endpoint.build_request(subscription_id=self._bindings["subscription_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.SubscriptionUpdate, if_match: str) -> RawResponse[wire.Subscription]:
        from .api.subscriptions import update_subscription as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, subscription_id=self._bindings["subscription_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def deliveries(self) -> RawSubscriptionsSubscriptionIdDeliveries:
        return RawSubscriptionsSubscriptionIdDeliveries(self._client, self._bindings)


class RawUsersMeAvatar(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.Profile]:
        from .api.tenancy import delete_user_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match), endpoint._parse_response, (200,), False, "none"
        )

    async def replace(self, *, body: File, if_match: str) -> RawResponse[wire.Profile]:
        from .api.tenancy import put_user_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), False, "none"
        )


class RawProvidersWebProviderId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.providers import delete_web_provider as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Provider]:
        from .api.providers import get_web_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def test(self) -> RawResponse[wire.ProviderTest]:
        from .api.providers import test_web_provider as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.ProviderUpdate, if_match: str) -> RawResponse[wire.Provider]:
        from .api.providers import update_web_provider as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawWorkspacesWorkspaceIdIcon(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.Workspace]:
        from .api.tenancy import delete_workspace_icon as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def get(self) -> RawResponse[File]:
        from .api.tenancy import get_workspace_icon as endpoint

        return await self._client._request(
            endpoint.build_request(workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def replace(self, *, body: File, if_match: str) -> RawResponse[wire.Workspace]:
        from .api.tenancy import put_workspace_icon as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawProvidersModelsProviderIdModels(Resource):
    async def get(self) -> RawResponse[list[wire.ProviderModel]]:
        from .api.providers import discover_model_provider_models as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsTemplatesTemplateId(Resource):
    async def duplicate(self, *, body: wire.TemplateDuplicate) -> RawResponse[wire.Template]:
        from .api.environments import duplicate_environment_template as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, template_id=self._bindings["template_id"]),
            endpoint._parse_response,
            (201,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.Template]:
        from .api.environments import get_environment_template as endpoint

        return await self._client._request(
            endpoint.build_request(template_id=self._bindings["template_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.TemplateUpdate, if_match: str) -> RawResponse[wire.Template]:
        from .api.environments import update_environment_template as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, template_id=self._bindings["template_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawModelsKey(Resource):
    async def duplicate(self, *, body: wire.ModelDuplicate) -> RawResponse[wire.Model]:
        from .api.models import duplicate_model as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, key=self._bindings["key"]), endpoint._parse_response, (201,), True, "none"
        )

    async def get(self) -> RawResponse[wire.Model]:
        from .api.models import get_model as endpoint

        return await self._client._request(
            endpoint.build_request(key=self._bindings["key"]), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def pricing(self) -> RawResponse[wire.ModelPricing]:
        from .api.models import get_model_pricing as endpoint

        return await self._client._request(
            endpoint.build_request(key=self._bindings["key"]), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def update(self, *, body: wire.ModelUpdate, if_match: str) -> RawResponse[wire.Model]:
        from .api.models import update_model as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, key=self._bindings["key"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawThreadsThreadIdInbox(Resource):
    async def list(
        self,
        *,
        status: builtins.list[wire.EntryStatus] | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        kind: wire.EntryKind | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.EntryPage | wire.EntrySummaryPage]:
        from .api.runs import list_inbox as endpoint

        return await self._client._request(
            endpoint.build_request(
                status=status, view=view, kind=kind, limit=limit, cursor=cursor, thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def reorder(self, *, body: wire.InboxOrder, if_match: str) -> RawResponse[wire.Thread]:
        from .api.runs import reorder_inbox as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def create(self, *, body: wire.Message, idempotency_key: str) -> RawResponse[wire.SubmissionReceipt]:
        from .api.runs import submit_message as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    def __call__(self, entry_id: str) -> RawThreadsThreadIdInboxEntryId:
        return RawThreadsThreadIdInboxEntryId(self._client, self._bind("entry_id", entry_id))


class RawThreadsThreadIdInboxEntryId(Resource):
    async def edit(self, *, body: wire.EntryUpdate, if_match: str) -> RawResponse[wire.SubmissionReceipt]:
        from .api.runs import edit_entry as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, if_match=if_match, entry_id=self._bindings["entry_id"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetInboxEntrySectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.EntrySummary | wire.InboxEntry | wire.TextRead]:
        from .api.runs import get_inbox_entry as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                entry_id=self._bindings["entry_id"],
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def withdraw(self, *, if_match: str) -> RawResponse[wire.SubmissionReceipt]:
        from .api.runs import withdraw_entry as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, entry_id=self._bindings["entry_id"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawConnectorsTriggersTriggerId(Resource):
    async def enable(self, *, if_match: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import enable_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def get(self) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import get_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def pause(self, *, if_match: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import pause_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def reconcile(self, *, if_match: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import reconcile_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def retire(self, *, if_match: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import retire_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.TriggerUpdate, if_match: str) -> RawResponse[wire.ConnectorTrigger]:
        from .api.connector_events import update_connector_trigger as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, trigger_id=self._bindings["trigger_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersEnvironmentsProviderIdReferences(Resource):
    async def get(self) -> RawResponse[wire.EnvironmentProviderReferences]:
        from .api.providers import environment_provider_references as endpoint

        return await self._client._request(
            endpoint.build_request(provider_id=self._bindings["provider_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawConnectionsConnectionIdToolsToolName(Resource):
    async def execute(self, *, body: wire.DirectArguments) -> RawResponse[wire.DirectResult]:
        from .api.connections import execute_connection_tool as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, connection_id=self._bindings["connection_id"], tool_name=self._bindings["tool_name"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawAssetsAssetId(Resource):
    async def get(self) -> RawResponse[wire.Asset]:
        from .api.assets import get_asset as endpoint

        return await self._client._request(
            endpoint.build_request(asset_id=self._bindings["asset_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def retire(self, *, if_match: str) -> RawResponse[wire.Asset]:
        from .api.assets import retire_asset as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, asset_id=self._bindings["asset_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def content(self) -> RawAssetsAssetIdContent:
        return RawAssetsAssetIdContent(self._client, self._bindings)


class RawThreadsThreadIdBrowsers(Resource):
    async def get(self) -> RawResponse[wire.BrowserBindingsView]:
        from .api.browsers import get_browser_bindings as endpoint

        return await self._client._request(
            endpoint.build_request(thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def replace(
        self, *, body: wire.BrowserBindingsUpdate, if_match: str
    ) -> RawResponse[wire.BrowserBindingsView]:
        from .api.browsers import replace_browser_bindings as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, thread_id=self._bindings["thread_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawSkillsBuiltin(Resource):
    async def list(self) -> RawResponse[wire.BuiltinSkillCatalog]:
        from .api.agents import list_builtin_skills as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, name: str) -> RawSkillsBuiltinName:
        return RawSkillsBuiltinName(self._client, self._bind("name", name))


class RawSkillsBuiltinName(Resource):
    async def get(self) -> RawResponse[wire.BuiltinSkillDetail]:
        from .api.agents import get_builtin_skill as endpoint

        return await self._client._request(
            endpoint.build_request(name=self._bindings["name"]), endpoint._parse_response, (200,), True, "safe_read"
        )

    @property
    def content(self) -> RawSkillsBuiltinNameContent:
        return RawSkillsBuiltinNameContent(self._client, self._bindings)


class RawEnvironmentsEnvironmentIdMetrics(Resource):
    async def query(self, *, body: wire.EnvironmentQuery) -> RawResponse[wire.LocalResult | wire.QueryResult]:
        from .api.environments import query_environment_metrics as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )

    @property
    def collector(self) -> RawEnvironmentsEnvironmentIdMetricsCollector:
        return RawEnvironmentsEnvironmentIdMetricsCollector(self._client, self._bindings)


class RawEnvironmentsEnvironmentIdMetricsCollector(Resource):
    async def get(self) -> RawResponse[wire.CollectorStatus]:
        from .api.environments import get_collector_status as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawConnectorsEvents(Resource):
    async def list(
        self, *, trigger_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.EventPage]:
        from .api.connector_events import list_connector_events as endpoint

        return await self._client._request(
            endpoint.build_request(trigger_id=trigger_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, event_id: str) -> RawConnectorsEventsEventId:
        return RawConnectorsEventsEventId(self._client, self._bind("event_id", event_id))


class RawConnectorsEventsEventId(Resource):
    async def get(self) -> RawResponse[wire.ConnectorEvent]:
        from .api.connector_events import get_connector_event as endpoint

        return await self._client._request(
            endpoint.build_request(event_id=self._bindings["event_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def retry(self, *, if_match: str) -> RawResponse[wire.ConnectorEvent]:
        from .api.connector_events import retry_connector_event as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, event_id=self._bindings["event_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawProvidersConnectorsProviderIdAppsAppEventTypes(Resource):
    async def list(self, *, refresh: bool | Omit = OMIT) -> RawResponse[wire.EventTypePage]:
        from .api.connector_events import list_connector_event_types as endpoint

        return await self._client._request(
            endpoint.build_request(
                refresh=refresh, app=self._bindings["app"], provider_id=self._bindings["provider_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, event_type: str) -> RawProvidersConnectorsProviderIdAppsAppEventTypesEventType:
        return RawProvidersConnectorsProviderIdAppsAppEventTypesEventType(
            self._client, self._bind("event_type", event_type)
        )


class RawProvidersConnectorsProviderIdAppsAppEventTypesEventType(Resource):
    async def get(self) -> RawResponse[wire.EventType]:
        from .api.connector_events import get_connector_event_type as endpoint

        return await self._client._request(
            endpoint.build_request(
                app=self._bindings["app"],
                event_type=self._bindings["event_type"],
                provider_id=self._bindings["provider_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMetricsDashboardsPreset(Resource):
    async def get(self) -> RawResponse[wire.DashboardConfig]:
        from .api.metrics_dashboards import get_dashboard_preset as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawSubscriptionsSubscriptionIdDeliveries(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.DeliveryPage]:
        from .api.subscriptions import list_deliveries as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, subscription_id=self._bindings["subscription_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, delivery_id: str) -> RawSubscriptionsSubscriptionIdDeliveriesDeliveryId:
        return RawSubscriptionsSubscriptionIdDeliveriesDeliveryId(self._client, self._bind("delivery_id", delivery_id))


class RawSubscriptionsSubscriptionIdDeliveriesDeliveryId(Resource):
    async def get(self) -> RawResponse[wire.WebhookDelivery]:
        from .api.subscriptions import get_delivery as endpoint

        return await self._client._request(
            endpoint.build_request(
                delivery_id=self._bindings["delivery_id"], subscription_id=self._bindings["subscription_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def redeliver(self) -> RawResponse[wire.WebhookDelivery]:
        from .api.subscriptions import redeliver as endpoint

        return await self._client._request(
            endpoint.build_request(
                delivery_id=self._bindings["delivery_id"], subscription_id=self._bindings["subscription_id"]
            ),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )


class RawEnvironmentsEnvironmentIdDesktopControl(Resource):
    async def get(self) -> RawResponse[wire.Control]:
        from .api.environments import get_desktop_control as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def renew(self, *, body: wire.Renew) -> RawResponse[wire.Control]:
        from .api.environments import renew_desktop_control as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def handback(self, *, if_match: str) -> RawResponse[wire.Control]:
        from .api.environments import return_desktop_control as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def takeover(self, *, body: wire.DesktopTakeover, if_match: str) -> RawResponse[wire.Control]:
        from .api.environments import take_over_desktop as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawEnvironmentsEgressCredentialsCredentialId(Resource):
    async def get(self) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import get_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def refresh(self) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import refresh_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def revoke(self, *, if_match: str) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import revoke_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )

    async def sync(self) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import sync_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    async def update(self, *, body: wire.CredentialUpdate, if_match: str) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import update_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def sessions(self) -> RawEnvironmentsEgressCredentialsCredentialIdSessions:
        return RawEnvironmentsEgressCredentialsCredentialIdSessions(self._client, self._bindings)

    @property
    def value(self) -> RawEnvironmentsEgressCredentialsCredentialIdValue:
        return RawEnvironmentsEgressCredentialsCredentialIdValue(self._client, self._bindings)


class RawEnvironmentsEnvironmentIdCreation(Resource):
    async def get(self) -> RawResponse[wire.CreationProgress | None]:
        from .api.environments import get_environment_creation as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsEnvironmentIdDesktopPreview(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.environments import get_environment_desktop_preview as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawFindingsFindingId(Resource):
    async def get(self) -> RawResponse[wire.Finding]:
        from .api.findings import get_finding as endpoint

        return await self._client._request(
            endpoint.build_request(finding_id=self._bindings["finding_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def update(self, *, body: wire.FindingUpdate, if_match: str) -> RawResponse[wire.Finding]:
        from .api.findings import update_finding as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, finding_id=self._bindings["finding_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def recurrences(self) -> RawFindingsFindingIdRecurrences:
        return RawFindingsFindingIdRecurrences(self._client, self._bindings)


class RawFindingsAnalyses(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.AnalysisPage]:
        from .api.findings import list_finding_analyses as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def create(self, *, body: wire.AnalysisCreate, idempotency_key: str) -> RawResponse[wire.Analysis]:
        from .api.findings import start_analysis as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, idempotency_key=idempotency_key),
            endpoint._parse_response,
            (200, 201),
            True,
            "idempotent_keyed_post",
        )

    def __call__(self, analysis_id: str) -> RawFindingsAnalysesAnalysisId:
        return RawFindingsAnalysesAnalysisId(self._client, self._bind("analysis_id", analysis_id))


class RawFindingsAnalysesAnalysisId(Resource):
    async def get(self) -> RawResponse[wire.Analysis]:
        from .api.findings import get_finding_analysis as endpoint

        return await self._client._request(
            endpoint.build_request(analysis_id=self._bindings["analysis_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawFindingsAutomationStatus(Resource):
    async def get(self) -> RawResponse[wire.AutomationStatus]:
        from .api.findings import get_finding_automation_status as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawEnvironmentsEnvironmentIdKubernetes(Resource):
    @property
    def diagnostics(self) -> RawEnvironmentsEnvironmentIdKubernetesDiagnostics:
        return RawEnvironmentsEnvironmentIdKubernetesDiagnostics(self._client, self._bindings)

    @property
    def logs(self) -> RawEnvironmentsEnvironmentIdKubernetesLogs:
        return RawEnvironmentsEnvironmentIdKubernetesLogs(self._client, self._bindings)


class RawEnvironmentsEnvironmentIdKubernetesDiagnostics(Resource):
    async def get(self) -> RawResponse[wire.InstanceDiagnostics]:
        from .api.environments import get_kubernetes_environment_diagnostics as endpoint

        return await self._client._request(
            endpoint.build_request(environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsEnvironmentIdKubernetesLogs(Resource):
    async def get(
        self, *, container: str | Omit | None = OMIT, previous: bool | Omit = OMIT, tail_lines: int | Omit = OMIT
    ) -> RawResponse[wire.Logs]:
        from .api.environments import get_kubernetes_environment_logs as endpoint

        return await self._client._request(
            endpoint.build_request(
                container=container,
                previous=previous,
                tail_lines=tail_lines,
                environment_id=self._bindings["environment_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawModelsMediaDefaults(Resource):
    async def get(self) -> RawResponse[wire.MediaDefaults]:
        from .api.models import get_media_defaults as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )

    async def replace(
        self, *, body: wire.MediaUnderstandingSelection, if_match: str
    ) -> RawResponse[wire.MediaDefaults]:
        from .api.models import replace_media_defaults as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match), endpoint._parse_response, (200,), True, "none"
        )


class RawMemoriesMemoryIdOrganization(Resource):
    async def get(self) -> RawResponse[wire.MemoryAutomation]:
        from .api.memory_organizations import get_memory_automation as endpoint

        return await self._client._request(
            endpoint.build_request(memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def replace(self, *, body: wire.OrganizationPolicy, if_match: str) -> RawResponse[wire.MemoryAutomation]:
        from .api.memory_organizations import update_memory_automation as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawMemoriesMemoryIdRevisions(Resource):
    async def list(
        self,
        *,
        path: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.MemoryRevisionPage]:
        from .api.memories import list_memory_revisions as endpoint

        return await self._client._request(
            endpoint.build_request(
                path=path, run_id=run_id, limit=limit, cursor=cursor, memory_id=self._bindings["memory_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def delete(self, *, path: str) -> RawResponse[wire.HistoryPurge]:
        from .api.memories import purge_history as endpoint

        return await self._client._request(
            endpoint.build_request(path=path, memory_id=self._bindings["memory_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    def __call__(self, seq: int) -> RawMemoriesMemoryIdRevisionsSeq:
        return RawMemoriesMemoryIdRevisionsSeq(self._client, self._bind("seq", seq))


class RawMemoriesMemoryIdRevisionsSeq(Resource):
    async def get(self) -> RawResponse[wire.MemoryRevisionDetail]:
        from .api.memories import get_memory_revision as endpoint

        return await self._client._request(
            endpoint.build_request(memory_id=self._bindings["memory_id"], seq=self._bindings["seq"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def restore(self, *, if_match: str | Omit | None = OMIT) -> RawResponse[wire.MemoryFileState]:
        from .api.memories import restore_memory_revision as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, memory_id=self._bindings["memory_id"], seq=self._bindings["seq"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawSessionsSessionId(Resource):
    async def get(self) -> RawResponse[wire.Session]:
        from .api.runs import get_session as endpoint

        return await self._client._request(
            endpoint.build_request(session_id=self._bindings["session_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def stream(self) -> AbstractAsyncContextManager[httpx.Response]:
        from .api.runs import session_stream as endpoint

        return self._client._stream(
            endpoint.build_request(session_id=self._bindings["session_id"]), (200,), True, "none"
        )

    async def update(self, *, body: wire.SessionUpdate, if_match: str) -> RawResponse[wire.Session]:
        from .api.runs import update_session as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, session_id=self._bindings["session_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def message_authors(self) -> RawSessionsSessionIdMessageAuthors:
        return RawSessionsSessionIdMessageAuthors(self._client, self._bindings)

    @property
    def threads(self) -> RawSessionsSessionIdThreads:
        return RawSessionsSessionIdThreads(self._client, self._bindings)


class RawSessionsSessionIdMessageAuthors(Resource):
    async def get(self, *, entry_id: list[str]) -> RawResponse[wire.MessageAuthors]:
        from .api.runs import get_message_authors as endpoint

        return await self._client._request(
            endpoint.build_request(entry_id=entry_id, session_id=self._bindings["session_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMetricsDataSourcesCapabilities(Resource):
    async def get(self) -> RawResponse[wire.Capabilities]:
        from .api.metrics_data_sources import get_metrics_capabilities as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawMetricsDataSourcesDeploymentPreset(Resource):
    async def get(self) -> RawResponse[wire.DeploymentPreset | None]:
        from .api.metrics_data_sources import get_metrics_deployment_preset as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawModelsCatalog(Resource):
    async def list(
        self,
        *,
        provider: str | Omit | None = OMIT,
        model: str | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        query: str | Omit | None = OMIT,
        capability: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
        section: wire.GetModelCatalogSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        text_limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ModelCatalog | wire.ModelCatalogPage | wire.TextRead]:
        from .api.models import get_model_catalog as endpoint

        return await self._client._request(
            endpoint.build_request(
                provider=provider,
                model=model,
                view=view,
                query=query,
                capability=capability,
                limit=limit,
                cursor=cursor,
                section=section,
                offset=offset,
                text_limit=text_limit,
                version=version,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMemoriesOrganizationsOrganizationIdCandidateDiff(Resource):
    async def get(self, *, path: str) -> RawResponse[wire.CandidateDiff]:
        from .api.memory_organizations import get_organization_candidate_diff as endpoint

        return await self._client._request(
            endpoint.build_request(path=path, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMemoriesOrganizationsOrganizationIdCandidateFile(Resource):
    async def get(self, *, path: str, candidate_seq: int) -> RawResponse[wire.CandidateFile]:
        from .api.memory_organizations import get_organization_candidate_file as endpoint

        return await self._client._request(
            endpoint.build_request(
                path=path, candidate_seq=candidate_seq, organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMemoriesOrganizationsOrganizationIdCandidateReplacement(Resource):
    async def get(self, *, candidate_seq: int, target_seq: int) -> RawResponse[wire.CandidateReplacement]:
        from .api.memory_organizations import get_organization_candidate_replacement as endpoint

        return await self._client._request(
            endpoint.build_request(
                candidate_seq=candidate_seq, target_seq=target_seq, organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawConnectionsRedirectUri(Resource):
    async def get(self) -> RawResponse[wire.OAuthRedirect]:
        from .api.connections import get_redirect_uri as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )


class RawRunsRunIdAgent(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetRunAgentSectionType0 | Omit | None = OMIT,
        part: wire.GetRunAgentPart | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.RunAgent | wire.RunAgentSummary | wire.TextRead]:
        from .api.runs import get_run_agent as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                section=section,
                part=part,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawRunsRunIdAttempts(Resource):
    async def list(self) -> RawResponse[wire.Attempts]:
        from .api.runs import list_run_attempts as endpoint

        return await self._client._request(
            endpoint.build_request(run_id=self._bindings["run_id"]), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, attempt_id: str) -> RawRunsRunIdAttemptsAttemptId:
        return RawRunsRunIdAttemptsAttemptId(self._client, self._bind("attempt_id", attempt_id))


class RawRunsRunIdAttemptsAttemptId(Resource):
    async def get(self) -> RawResponse[wire.AttemptView]:
        from .api.runs import get_run_attempt as endpoint

        return await self._client._request(
            endpoint.build_request(attempt_id=self._bindings["attempt_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def trace(self) -> RawRunsRunIdAttemptsAttemptIdTrace:
        return RawRunsRunIdAttemptsAttemptIdTrace(self._client, self._bindings)


class RawRunsRunIdContents(Resource):
    def __call__(self, content_id: str) -> RawRunsRunIdContentsContentId:
        return RawRunsRunIdContentsContentId(self._client, self._bind("content_id", content_id))


class RawRunsRunIdContentsContentId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        offset: int | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ContentSummary | wire.RunContent | wire.TextRead]:
        from .api.runs import get_run_content as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                content_id=self._bindings["content_id"],
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawRunsRunIdLineage(Resource):
    async def list(self, *, cursor: str | Omit | None = OMIT, limit: int | Omit = OMIT) -> RawResponse[wire.RunPage]:
        from .api.runs import get_run_lineage as endpoint

        return await self._client._request(
            endpoint.build_request(cursor=cursor, limit=limit, run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSchedulesScheduleIdOccurrences(Resource):
    async def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        status: wire.OccurrenceStatus | Omit | None = OMIT,
        trigger: wire.ScheduleTrigger | Omit | None = OMIT,
        created_after: datetime.datetime | Omit | None = OMIT,
        created_before: datetime.datetime | Omit | None = OMIT,
        unfinished: bool | Omit | None = OMIT,
        include: Literal["execution"] | Omit | None = OMIT,
    ) -> RawResponse[wire.OccurrencePage]:
        from .api.schedules import list_schedule_occurrences as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                cursor=cursor,
                status=status,
                trigger=trigger,
                created_after=created_after,
                created_before=created_before,
                unfinished=unfinished,
                include=include,
                schedule_id=self._bindings["schedule_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, occurrence_id: str) -> RawSchedulesScheduleIdOccurrencesOccurrenceId:
        return RawSchedulesScheduleIdOccurrencesOccurrenceId(self._client, self._bind("occurrence_id", occurrence_id))


class RawSchedulesScheduleIdOccurrencesOccurrenceId(Resource):
    async def get(self, *, include: Literal["execution"] | Omit | None = OMIT) -> RawResponse[wire.Occurrence]:
        from .api.schedules import get_schedule_occurrence as endpoint

        return await self._client._request(
            endpoint.build_request(
                include=include,
                occurrence_id=self._bindings["occurrence_id"],
                schedule_id=self._bindings["schedule_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSchedulesScheduleIdStatus(Resource):
    async def get(self) -> RawResponse[wire.ScheduleStatus]:
        from .api.schedules import get_schedule_status as endpoint

        return await self._client._request(
            endpoint.build_request(schedule_id=self._bindings["schedule_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawThreadsThreadIdSessionBindings(Resource):
    def __call__(self, environment_id: str) -> RawThreadsThreadIdSessionBindingsEnvironmentId:
        return RawThreadsThreadIdSessionBindingsEnvironmentId(
            self._client, self._bind("environment_id", environment_id)
        )


class RawThreadsThreadIdSessionBindingsEnvironmentId(Resource):
    def __call__(self, name: str) -> RawThreadsThreadIdSessionBindingsEnvironmentIdName:
        return RawThreadsThreadIdSessionBindingsEnvironmentIdName(self._client, self._bind("name", name))


class RawThreadsThreadIdSessionBindingsEnvironmentIdName(Resource):
    async def get(self) -> RawResponse[wire.SessionBindingView]:
        from .api.environments import get_session_binding as endpoint

        return await self._client._request(
            endpoint.build_request(
                environment_id=self._bindings["environment_id"],
                name=self._bindings["name"],
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def replace(self, *, body: wire.SessionBindingUpdate, if_match: str) -> RawResponse[wire.SessionBindingView]:
        from .api.environments import update_session_binding as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body,
                if_match=if_match,
                environment_id=self._bindings["environment_id"],
                name=self._bindings["name"],
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawSkillsSkillIdRevisionsRevisionId(Resource):
    async def get(self) -> RawResponse[wire.SkillRevision]:
        from .api.skills import get_skill_revision as endpoint

        return await self._client._request(
            endpoint.build_request(revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def set_default(self, *, if_match: str) -> RawResponse[wire.Skill]:
        from .api.skills import set_default_skill_revision as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )

    @property
    def content(self) -> RawSkillsSkillIdRevisionsRevisionIdContent:
        return RawSkillsSkillIdRevisionsRevisionIdContent(self._client, self._bindings)

    @property
    def files(self) -> RawSkillsSkillIdRevisionsRevisionIdFiles:
        return RawSkillsSkillIdRevisionsRevisionIdFiles(self._client, self._bindings)


class RawMemoriesSpacesSpaceIdOrganization(Resource):
    async def get(self) -> RawResponse[wire.SpaceOrganizationStatus]:
        from .api.memory_spaces import get_space_organization as endpoint

        return await self._client._request(
            endpoint.build_request(space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawTraces(Resource):
    async def list(
        self,
        *,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        skill_available: str | Omit | None = OMIT,
        skill_accessed: str | Omit | None = OMIT,
        attribute: builtins.list[str] | Omit | None = OMIT,
        started_after: datetime.datetime | Omit | None = OMIT,
        started_before: datetime.datetime | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        status: wire.ListTracesStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SpanPage | wire.SpanReadPage]:
        from .api.runs import list_traces as endpoint

        return await self._client._request(
            endpoint.build_request(
                session_id=session_id,
                thread_id=thread_id,
                run_id=run_id,
                agent_id=agent_id,
                skill_available=skill_available,
                skill_accessed=skill_accessed,
                attribute=attribute,
                started_after=started_after,
                started_before=started_before,
                view=view,
                status=status,
                kind=kind,
                tool_name=tool_name,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, trace_id: str) -> RawTracesTraceId:
        return RawTracesTraceId(self._client, self._bind("trace_id", trace_id))

    @property
    def backend(self) -> RawTracesBackend:
        return RawTracesBackend(self._client, self._bindings)

    @property
    def search(self) -> RawTracesSearch:
        return RawTracesSearch(self._client, self._bindings)


class RawTracesTraceId(Resource):
    async def get(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        section: wire.GetTraceSectionType0 | Omit | None = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.Span | wire.SpanSummary | wire.TextRead]:
        from .api.runs import get_trace as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                trace_id=self._bindings["trace_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def spans(self) -> RawTracesTraceIdSpans:
        return RawTracesTraceIdSpans(self._client, self._bindings)


class RawTracesBackend(Resource):
    async def get(self) -> RawResponse[wire.TraceBackend]:
        from .api.runs import get_trace_backend as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawTracesTraceIdSpans(Resource):
    async def list(
        self,
        *,
        view: wire.ListTraceSpansView | Omit = OMIT,
        status: wire.ListTraceSpansStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SpanPage | wire.SpanReadPage]:
        from .api.runs import list_trace_spans as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                status=status,
                kind=kind,
                tool_name=tool_name,
                limit=limit,
                cursor=cursor,
                trace_id=self._bindings["trace_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, span_id: str) -> RawTracesTraceIdSpansSpanId:
        return RawTracesTraceIdSpansSpanId(self._client, self._bind("span_id", span_id))


class RawTracesTraceIdSpansSpanId(Resource):
    async def get(self) -> RawResponse[wire.Span]:
        from .api.runs import get_trace_span as endpoint

        return await self._client._request(
            endpoint.build_request(span_id=self._bindings["span_id"], trace_id=self._bindings["trace_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    @property
    def content(self) -> RawTracesTraceIdSpansSpanIdContent:
        return RawTracesTraceIdSpansSpanIdContent(self._client, self._bindings)


class RawOrganizationsOrganizationIdUpdateNotices(Resource):
    async def get(self) -> RawResponse[wire.UpdateNotices]:
        from .api.tenancy import get_update_notices as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawUsersUserId(Resource):
    @property
    def avatar(self) -> RawUsersUserIdAvatar:
        return RawUsersUserIdAvatar(self._client, self._bindings)


class RawUsersUserIdAvatar(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.tenancy import get_user_avatar as endpoint

        return await self._client._request(
            endpoint.build_request(user_id=self._bindings["user_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawAssetsStorage(Resource):
    async def get(self) -> RawResponse[wire.WorkspaceStorage]:
        from .api.assets import get_workspace_storage as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawConnectionsConnectionIdToolsIndex(Resource):
    async def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.CatalogIndex]:
        from .api.connections import index_connection_tools as endpoint

        return await self._client._request(
            endpoint.build_request(
                query=query, limit=limit, cursor=cursor, connection_id=self._bindings["connection_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawProvidersConnectorsProviderIdAppsAppActionsIndex(Resource):
    async def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.CatalogIndex]:
        from .api.connections import index_connector_actions as endpoint

        return await self._client._request(
            endpoint.build_request(
                query=query,
                limit=limit,
                cursor=cursor,
                app=self._bindings["app"],
                provider_id=self._bindings["provider_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawAgentsToolsetsIndex(Resource):
    async def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.CatalogIndex]:
        from .api.agents import index_toolsets as endpoint

        return await self._client._request(
            endpoint.build_request(query=query, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsersMeAuditEvents(Resource):
    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.AuditPage]:
        from .api.tenancy import list_account_audit_events as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), False, "safe_read"
        )


class RawOrganizationsOrganizationIdAppPlugins(Resource):
    async def list(self) -> RawResponse[wire.AppPlugins]:
        from .api.app_plugins import list_app_plugins as endpoint

        return await self._client._request(
            endpoint.build_request(organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    async def update(self, *, body: wire.AppThemeUpdate, if_match: str) -> RawResponse[wire.AppPlugins]:
        from .api.app_plugins import update_app_plugin_defaults as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    def __call__(self, app_id: str) -> RawOrganizationsOrganizationIdAppPluginsAppId:
        return RawOrganizationsOrganizationIdAppPluginsAppId(self._client, self._bind("app_id", app_id))


class RawRunsRunIdAttemptsAttemptIdTrace(Resource):
    async def list(
        self,
        *,
        view: wire.ReadView | Omit = OMIT,
        status: wire.ListAttemptSpansStatusType0 | Omit | None = OMIT,
        kind: str | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.SpanPage | wire.SpanReadPage]:
        from .api.runs import list_attempt_spans as endpoint

        return await self._client._request(
            endpoint.build_request(
                view=view,
                status=status,
                kind=kind,
                tool_name=tool_name,
                limit=limit,
                cursor=cursor,
                attempt_id=self._bindings["attempt_id"],
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsEgressCredentialsCredentialIdSessions(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SessionCredentialPage]:
        from .api.egress_credentials import list_credential_sessions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsEnvironmentIdCredentialSessions(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SessionCredentialPage]:
        from .api.egress_credentials import list_environment_credential_sessions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawFindingsFindingIdRecurrences(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.RecurrencePage]:
        from .api.findings import list_finding_recurrences as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, finding_id=self._bindings["finding_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsersMeLoginSessions(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.LoginSessionPage]:
        from .api.tenancy import list_login_sessions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor), endpoint._parse_response, (200,), False, "safe_read"
        )

    def __call__(self, session_id: str) -> RawUsersMeLoginSessionsSessionId:
        return RawUsersMeLoginSessionsSessionId(self._client, self._bind("session_id", session_id))


class RawRunsRunIdMcpInputs(Resource):
    async def list(self) -> RawResponse[builtins.list[wire.McpElicitation]]:
        from .api.runs import list_mcp_inputs as endpoint

        return await self._client._request(
            endpoint.build_request(run_id=self._bindings["run_id"]), endpoint._parse_response, (200,), True, "safe_read"
        )

    def __call__(self, request_id: str) -> RawRunsRunIdMcpInputsRequestId:
        return RawRunsRunIdMcpInputsRequestId(self._client, self._bind("request_id", request_id))


class RawConnectionsMcpServers(Resource):
    async def list(
        self, *, query: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.McpServerPage]:
        from .api.connections import list_mcp_servers as endpoint

        return await self._client._request(
            endpoint.build_request(query=query, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawOrganizationsOrganizationIdMembers(Resource):
    async def list(
        self,
        *,
        kind: wire.ListMembersKindType0 | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.MemberPage]:
        from .api.tenancy import list_members as endpoint

        return await self._client._request(
            endpoint.build_request(
                kind=kind, limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, user_id: str) -> RawOrganizationsOrganizationIdMembersUserId:
        return RawOrganizationsOrganizationIdMembersUserId(self._client, self._bind("user_id", user_id))


class RawMemoriesGuidancePresets(Resource):
    async def list(self) -> RawResponse[wire.MemoryGuidancePresets]:
        from .api.memories import list_memory_guidance_presets as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawOrganizationsOrganizationIdAuditEvents(Resource):
    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.AuditPage]:
        from .api.tenancy import list_organization_audit_events as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, organization_id=self._bindings["organization_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawAgentsPlugins(Resource):
    async def list(self) -> RawResponse[wire.PluginCatalog]:
        from .api.agents import list_plugins as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawProvidersTypes(Resource):
    def __call__(self, kind: wire.ListProviderTypesKind) -> RawProvidersTypesKind:
        return RawProvidersTypesKind(self._client, self._bind("kind", kind))


class RawProvidersTypesKind(Resource):
    async def list(self) -> RawResponse[wire.ProviderTypePage]:
        from .api.providers import list_provider_types as endpoint

        return await self._client._request(
            endpoint.build_request(kind=self._bindings["kind"]), endpoint._parse_response, (200,), True, "safe_read"
        )


class RawRunsRunIdItems(Resource):
    async def get(
        self,
        *,
        before: int | Omit | None = OMIT,
        after: int | Omit | None = OMIT,
        limit: int | Omit | None = OMIT,
        view: wire.ReadView | Omit = OMIT,
        kind: wire.ItemKind | Omit | None = OMIT,
        state: wire.ItemState | Omit | None = OMIT,
        tool_name: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ItemPage | wire.RunItems]:
        from .api.runs import list_run_items as endpoint

        return await self._client._request(
            endpoint.build_request(
                before=before,
                after=after,
                limit=limit,
                view=view,
                kind=kind,
                state=state,
                tool_name=tool_name,
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    def __call__(self, item_id: str) -> RawRunsRunIdItemsItemId:
        return RawRunsRunIdItemsItemId(self._client, self._bind("item_id", item_id))


class RawUsageRuns(Resource):
    async def list(
        self,
        *,
        run_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        session_id: str | Omit | None = OMIT,
        ingested_after: datetime.datetime | Omit | None = OMIT,
        ingested_before: datetime.datetime | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.RunUsagePage]:
        from .api.usage import list_run_usage as endpoint

        return await self._client._request(
            endpoint.build_request(
                run_id=run_id,
                thread_id=thread_id,
                session_id=session_id,
                ingested_after=ingested_after,
                ingested_before=ingested_before,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnections(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT, ready_only: bool | Omit = OMIT
    ) -> RawResponse[wire.ConnectionAccessPage]:
        from .api.connections import list_service_account_connections as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                cursor=cursor,
                ready_only=ready_only,
                account_id=self._bindings["account_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, connection_id: str) -> RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId:
        return RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId(
            self._client, self._bind("connection_id", connection_id)
        )


class RawSessionsSessionIdThreads(Resource):
    async def list(
        self,
        *,
        origin: builtins.list[wire.ListSessionThreadsOriginType0Item] | Omit | None = OMIT,
        thread_id: builtins.list[str] | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ThreadNavigationPage]:
        from .api.runs import list_session_threads as endpoint

        return await self._client._request(
            endpoint.build_request(
                origin=origin, thread_id=thread_id, limit=limit, cursor=cursor, session_id=self._bindings["session_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsageSessions(Resource):
    async def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        agent_id: str,
    ) -> RawResponse[wire.SessionUsagePage]:
        from .api.usage import list_session_usage as endpoint

        return await self._client._request(
            endpoint.build_request(
                start=start, end=end, principal_id=principal_id, limit=limit, cursor=cursor, agent_id=agent_id
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawMemoriesSpacesSpaceIdOrganizations(Resource):
    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.RunPage]:
        from .api.memory_spaces import list_space_organizations as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )

    async def create(self) -> RawResponse[wire.SpaceOrganizationStatus]:
        from .api.memory_spaces import organize_space as endpoint

        return await self._client._request(
            endpoint.build_request(space_id=self._bindings["space_id"]), endpoint._parse_response, (202,), True, "none"
        )


class RawMemoriesSpacesSpaceIdSessions(Resource):
    async def list(
        self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.SessionPage]:
        from .api.memory_spaces import list_space_sessions as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, space_id=self._bindings["space_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawThreadsThreadIdRuns(Resource):
    async def list(
        self,
        *,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
        anchor: str | Omit | None = OMIT,
        sort: wire.ListThreadRunsSortType0 | Omit | None = OMIT,
        direction: wire.ListThreadRunsDirection | Omit = OMIT,
    ) -> RawResponse[wire.ThreadRunPage]:
        from .api.runs import list_thread_runs as endpoint

        return await self._client._request(
            endpoint.build_request(
                limit=limit,
                cursor=cursor,
                anchor=anchor,
                sort=sort,
                direction=direction,
                thread_id=self._bindings["thread_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsageMembers(Resource):
    async def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.MemberUsagePage]:
        from .api.usage import list_usage_members as endpoint

        return await self._client._request(
            endpoint.build_request(start=start, end=end, principal_id=principal_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawWorkspacesWorkspaceIdAuditEvents(Resource):
    async def list(self, *, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT) -> RawResponse[wire.AuditPage]:
        from .api.tenancy import list_workspace_audit_events as endpoint

        return await self._client._request(
            endpoint.build_request(limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )


class RawWorkspacesWorkspaceIdKeys(Resource):
    async def list(
        self, *, principal_id: str | Omit | None = OMIT, limit: int | Omit = OMIT, cursor: str | Omit | None = OMIT
    ) -> RawResponse[wire.ApiKeyPage]:
        from .api.tenancy import list_workspace_keys as endpoint

        return await self._client._request(
            endpoint.build_request(
                principal_id=principal_id, limit=limit, cursor=cursor, workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "safe_read",
        )

    def __call__(self, key_id: str) -> RawWorkspacesWorkspaceIdKeysKeyId:
        return RawWorkspacesWorkspaceIdKeysKeyId(self._client, self._bind("key_id", key_id))


class RawUsageRecords(Resource):
    def __call__(self, record_id: str) -> RawUsageRecordsRecordId:
        return RawUsageRecordsRecordId(self._client, self._bind("record_id", record_id))


class RawUsageRecordsRecordId(Resource):
    @property
    def metrics(self) -> RawUsageRecordsRecordIdMetrics:
        return RawUsageRecordsRecordIdMetrics(self._client, self._bindings)


class RawUsageRecordsRecordIdMetrics(Resource):
    async def get(self) -> RawResponse[wire.ModelRequestMetrics]:
        from .api.usage import model_request_metrics as endpoint

        return await self._client._request(
            endpoint.build_request(record_id=self._bindings["record_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawRunsRunIdAppsAppIdOpen(Resource):
    async def create(self) -> RawResponse[wire.OpenedApp]:
        from .api.runs import open_run_app as endpoint

        return await self._client._request(
            endpoint.build_request(app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawSchedulesPreview(Resource):
    async def create(self, *, body: wire.SchedulePreviewRequest) -> RawResponse[wire.SchedulePreview]:
        from .api.schedules import preview_schedule as endpoint

        return await self._client._request(
            endpoint.build_request(body=body), endpoint._parse_response, (200,), True, "safe_repeat_post"
        )


class RawMetricsDevicesDeviceIdMetrics(Resource):
    async def query(self, *, body: wire.EnvironmentQuery) -> RawResponse[wire.LocalResult | wire.QueryResult]:
        from .api.monitoring_devices import query_device_metrics as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, device_id=self._bindings["device_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_repeat_post",
        )


class RawAssetsAssetIdContent(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.assets import read_asset_content as endpoint

        return await self._client._request(
            endpoint.build_request(asset_id=self._bindings["asset_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSkillsBuiltinNameContent(Resource):
    async def get(self, *, package_digest: str | Omit | None = OMIT) -> RawResponse[File]:
        from .api.agents import read_builtin_skill_archive as endpoint

        return await self._client._request(
            endpoint.build_request(package_digest=package_digest, name=self._bindings["name"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawRunsRunIdAppsAppIdResources(Resource):
    @property
    def read(self) -> RawRunsRunIdAppsAppIdResourcesRead:
        return RawRunsRunIdAppsAppIdResourcesRead(self._client, self._bindings)


class RawRunsRunIdAppsAppIdResourcesRead(Resource):
    async def create(self, *, body: wire.AppResourceRead) -> RawResponse[wire.AppResource]:
        from .api.runs import read_run_app_resource as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, app_id=self._bindings["app_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawRunsRunIdItemsItemId(Resource):
    @property
    def content(self) -> RawRunsRunIdItemsItemIdContent:
        return RawRunsRunIdItemsItemIdContent(self._client, self._bindings)


class RawRunsRunIdItemsItemIdContent(Resource):
    async def get(
        self,
        *,
        ordinal: int,
        field: wire.ReadRunItemContentField | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.TextRead]:
        from .api.runs import read_run_item_content as endpoint

        return await self._client._request(
            endpoint.build_request(
                ordinal=ordinal,
                field=field,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                item_id=self._bindings["item_id"],
                run_id=self._bindings["run_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSkillsSkillIdRevisionsRevisionIdContent(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.skills import read_skill_archive as endpoint

        return await self._client._request(
            endpoint.build_request(revision_id=self._bindings["revision_id"], skill_id=self._bindings["skill_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawSkillsSkillIdRevisionsRevisionIdFiles(Resource):
    def __call__(self, path: str) -> RawSkillsSkillIdRevisionsRevisionIdFilesPath:
        return RawSkillsSkillIdRevisionsRevisionIdFilesPath(self._client, self._bind("path", path))


class RawSkillsSkillIdRevisionsRevisionIdFilesPath(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.skills import read_skill_file as endpoint

        return await self._client._request(
            endpoint.build_request(
                path=self._bindings["path"],
                revision_id=self._bindings["revision_id"],
                skill_id=self._bindings["skill_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawTracesTraceIdSpansSpanIdContent(Resource):
    async def get(
        self,
        *,
        section: wire.ReadSpanContentSection | Omit = OMIT,
        offset: int | Omit = OMIT,
        limit: int | Omit = OMIT,
        version: str | Omit | None = OMIT,
        query: str | Omit | None = OMIT,
    ) -> RawResponse[wire.TextRead]:
        from .api.runs import read_span_content as endpoint

        return await self._client._request(
            endpoint.build_request(
                section=section,
                offset=offset,
                limit=limit,
                version=version,
                query=query,
                span_id=self._bindings["span_id"],
                trace_id=self._bindings["trace_id"],
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawAuthInviteLinks(Resource):
    def __call__(self, link_id: str) -> RawAuthInviteLinksLinkId:
        return RawAuthInviteLinksLinkId(self._client, self._bind("link_id", link_id))


class RawAuthInviteLinksLinkId(Resource):
    async def redeem(self, *, body: wire.InviteLinkRedeem) -> RawResponse[wire.InviteLinkRedeemResult]:
        from .api.tenancy import redeem_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, link_id=self._bindings["link_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def register(self, *, body: wire.InviteLinkRegister) -> RawResponse[wire.LoginOutput]:
        from .api.auth import register_with_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, link_id=self._bindings["link_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawThreadsThreadIdMemoriesName(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[None]:
        from .api.memories import remove_memory_mount as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, name=self._bindings["name"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )

    async def update(self, *, body: wire.MemoryMountUpdate, if_match: str) -> RawResponse[wire.MemoryMount]:
        from .api.memories import update_memory_mount as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body, if_match=if_match, name=self._bindings["name"], thread_id=self._bindings["thread_id"]
            ),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawOrganizationsOrganizationIdInvitationsInvitationId(Resource):
    async def resend(self, *, if_match: str) -> RawResponse[wire.InvitationReceipt]:
        from .api.tenancy import resend_organization_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match,
                invitation_id=self._bindings["invitation_id"],
                organization_id=self._bindings["organization_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def revoke(self, *, if_match: str) -> RawResponse[wire.Invitation]:
        from .api.tenancy import revoke_organization_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match,
                invitation_id=self._bindings["invitation_id"],
                organization_id=self._bindings["organization_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawWorkspacesWorkspaceIdInvitationsInvitationId(Resource):
    async def resend(self, *, if_match: str) -> RawResponse[wire.InvitationReceipt]:
        from .api.tenancy import resend_workspace_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match,
                invitation_id=self._bindings["invitation_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )

    async def revoke(self, *, if_match: str) -> RawResponse[wire.Invitation]:
        from .api.tenancy import revoke_workspace_invitation as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match,
                invitation_id=self._bindings["invitation_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawOrganizationsOrganizationIdMembersUserId(Resource):
    @property
    def password_reset(self) -> RawOrganizationsOrganizationIdMembersUserIdPasswordReset:
        return RawOrganizationsOrganizationIdMembersUserIdPasswordReset(self._client, self._bindings)


class RawOrganizationsOrganizationIdMembersUserIdPasswordReset(Resource):
    async def create(self) -> RawResponse[wire.PasswordResetReceipt]:
        from .api.tenancy import reset_member_password as endpoint

        return await self._client._request(
            endpoint.build_request(
                organization_id=self._bindings["organization_id"], user_id=self._bindings["user_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawRunsRunIdMcpInputsRequestId(Resource):
    async def respond(self, *, body: wire.McpInputResponse) -> RawResponse[None]:
        from .api.runs import respond_to_mcp_input as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, request_id=self._bindings["request_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (204,),
            True,
            "none",
        )


class RawUsersMeLoginSessionsSessionId(Resource):
    async def delete(self) -> RawResponse[None]:
        from .api.tenancy import revoke_login_session as endpoint

        return await self._client._request(
            endpoint.build_request(session_id=self._bindings["session_id"]),
            endpoint._parse_response,
            (204,),
            False,
            "none",
        )


class RawOrganizationsOrganizationIdInviteLinksLinkId(Resource):
    async def revoke(self, *, if_match: str) -> RawResponse[wire.InviteLink]:
        from .api.tenancy import revoke_organization_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, link_id=self._bindings["link_id"], organization_id=self._bindings["organization_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawUsersMeKeysKeyId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.ApiKey]:
        from .api.tenancy import revoke_user_key as endpoint

        return await self._client._request(
            endpoint.build_request(if_match=if_match, key_id=self._bindings["key_id"]),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawWorkspacesWorkspaceIdInviteLinksLinkId(Resource):
    async def revoke(self, *, if_match: str) -> RawResponse[wire.InviteLink]:
        from .api.tenancy import revoke_workspace_invite_link as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, link_id=self._bindings["link_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawWorkspacesWorkspaceIdKeysKeyId(Resource):
    async def delete(self, *, if_match: str) -> RawResponse[wire.ApiKey]:
        from .api.tenancy import revoke_workspace_key as endpoint

        return await self._client._request(
            endpoint.build_request(
                if_match=if_match, key_id=self._bindings["key_id"], workspace_id=self._bindings["workspace_id"]
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawEnvironmentsEgressCredentialsCredentialIdValue(Resource):
    async def replace(self, *, body: wire.CredentialRotation, if_match: str) -> RawResponse[wire.Credential]:
        from .api.egress_credentials import rotate_egress_credential as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, credential_id=self._bindings["credential_id"]),
            endpoint._parse_response,
            (202,),
            True,
            "none",
        )


class RawRunsRunIdImages(Resource):
    def __call__(self, image_id: str) -> RawRunsRunIdImagesImageId:
        return RawRunsRunIdImagesImageId(self._client, self._bind("image_id", image_id))


class RawRunsRunIdImagesImageId(Resource):
    async def get(self) -> RawResponse[File]:
        from .api.runs import run_image as endpoint

        return await self._client._request(
            endpoint.build_request(image_id=self._bindings["image_id"], run_id=self._bindings["run_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawTracesSearch(Resource):
    async def list(
        self,
        *,
        session_id: str | Omit | None = OMIT,
        thread_id: str | Omit | None = OMIT,
        run_id: str | Omit | None = OMIT,
        agent_id: str | Omit | None = OMIT,
        skill_available: str | Omit | None = OMIT,
        skill_accessed: str | Omit | None = OMIT,
        attribute: builtins.list[str] | Omit = OMIT,
        started_after: datetime.datetime,
        started_before: datetime.datetime,
        order_by: wire.SearchTracesOrderBy | Omit = OMIT,
        direction: wire.SearchTracesDirection | Omit = OMIT,
        min_duration_seconds: float | str | Omit | None = OMIT,
        max_duration_seconds: float | str | Omit | None = OMIT,
        min_cost_usd: float | str | Omit | None = OMIT,
        max_cost_usd: float | str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.TraceSearchPage]:
        from .api.runs import search_traces as endpoint

        return await self._client._request(
            endpoint.build_request(
                session_id=session_id,
                thread_id=thread_id,
                run_id=run_id,
                agent_id=agent_id,
                skill_available=skill_available,
                skill_accessed=skill_accessed,
                attribute=attribute,
                started_after=started_after,
                started_before=started_before,
                order_by=order_by,
                direction=direction,
                min_duration_seconds=min_duration_seconds,
                max_duration_seconds=max_duration_seconds,
                min_cost_usd=min_cost_usd,
                max_cost_usd=max_cost_usd,
                limit=limit,
                cursor=cursor,
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawEnvironmentsEnvironmentIdMetricsBinding(Resource):
    async def replace(self, *, body: wire.Selection, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import select_metrics_source as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawAuthSession(Resource):
    async def get(self) -> RawResponse[wire.SessionProfile]:
        from .api.auth import session_profile as endpoint

        return await self._client._request(
            endpoint.build_request(), endpoint._parse_response, (200,), False, "safe_read"
        )


class RawEnvironmentsEnvironmentIdDebugHold(Resource):
    async def replace(self, *, body: wire.DebugHold, if_match: str) -> RawResponse[wire.EnvironmentView]:
        from .api.environments import set_environment_debug_hold as endpoint

        return await self._client._request(
            endpoint.build_request(body=body, if_match=if_match, environment_id=self._bindings["environment_id"]),
            endpoint._parse_response,
            (200,),
            True,
            "none",
        )


class RawWorkspacesWorkspaceIdServiceAccountsAccountIdConnectionsConnectionId(Resource):
    async def set_access(self, *, body: wire.ConnectionAccessUpdate) -> RawResponse[wire.ConnectionAccess]:
        from .api.connections import set_service_account_connection_access as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body,
                account_id=self._bindings["account_id"],
                connection_id=self._bindings["connection_id"],
                workspace_id=self._bindings["workspace_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawOrganizationsOrganizationIdAppPluginsAppId(Resource):
    async def replace(self, *, body: wire.AppUpdate, if_match: str) -> RawResponse[wire.AppPlugins]:
        from .api.app_plugins import update_app_plugin as endpoint

        return await self._client._request(
            endpoint.build_request(
                body=body,
                if_match=if_match,
                app_id=self._bindings["app_id"],
                organization_id=self._bindings["organization_id"],
            ),
            endpoint._parse_response,
            (200,),
            False,
            "none",
        )


class RawUsageAgents(Resource):
    async def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.AgentUsagePage]:
        from .api.usage import usage_agents as endpoint

        return await self._client._request(
            endpoint.build_request(start=start, end=end, principal_id=principal_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsageModels(Resource):
    async def list(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        limit: int | Omit = OMIT,
        cursor: str | Omit | None = OMIT,
    ) -> RawResponse[wire.ModelUsagePage]:
        from .api.usage import usage_models as endpoint

        return await self._client._request(
            endpoint.build_request(start=start, end=end, principal_id=principal_id, limit=limit, cursor=cursor),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )


class RawUsageOverview(Resource):
    async def get(
        self,
        *,
        start: datetime.datetime,
        end: datetime.datetime,
        principal_id: str | Omit | None = OMIT,
        group_by: Omit | wire.UsageOverviewGroupByType0 | None = OMIT,
        metric: wire.UsageOverviewMetric | Omit = OMIT,
        timezone: str | Omit = OMIT,
    ) -> RawResponse[wire.UsageOverview]:
        from .api.usage import usage_overview as endpoint

        return await self._client._request(
            endpoint.build_request(
                start=start, end=end, principal_id=principal_id, group_by=group_by, metric=metric, timezone=timezone
            ),
            endpoint._parse_response,
            (200,),
            True,
            "safe_read",
        )
