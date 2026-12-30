"""Apply the SDK overlay to the existing generated request builders and parsers."""

import ast
import keyword
import re
from dataclasses import dataclass, field
from pathlib import Path

METHODS = {"get", "post", "put", "patch", "delete", "head", "options", "trace"}
EXCLUDED = {"start_oidc_sign_in", "finish_oidc_sign_in", "oidc_backchannel_logout", "receive_connector_webhook"}
STREAMS = {"thread_stream": "ThreadStream", "session_stream": "SessionStream"}
HELPERS = {
    "AgentsAgentId": "AgentMethods",
    "RunsRunId": "RunMethods",
    "ThreadsThreadIdInboxEntryId": "InboxMethods",
    "ThreadsThreadIdToolExecutionsExecutionId": "ExecutionMethods",
    "RunsRunIdMcpInputsRequestId": "McpMethods",
    "Assets": "AssetMethods",
    "Realtime": "RealtimeMethods",
}


def validate_overlay(document: dict, overlay: dict) -> dict:
    ops = {}
    for path, item in document["paths"].items():
        for method, op in item.items():
            if method in METHODS:
                name = op["operationId"]
                if name in ops:
                    raise ValueError(f"Duplicate OpenAPI operation: {name}")
                ops[name] = (method.upper(), path, op)
    rows = overlay["operations"]
    excluded = overlay["excluded"]
    if ops.keys() != rows.keys() | excluded.keys() or rows.keys() & excluded.keys():
        raise ValueError(f"Overlay coverage drift: {sorted(ops.keys() ^ (rows.keys() | excluded.keys()))}")
    if excluded.keys() != EXCLUDED:
        raise ValueError("Overlay ingress exclusions changed")
    members: set[tuple[str, ...]] = set()
    resources, methods = set(), set()
    for name, row in (rows | excluded).items():
        method, path, op = ops[name]
        if (method, path) != (row["method"], row["path"]):
            raise ValueError(f"Overlay wire path drift: {name}")
        if name in excluded:
            continue
        node = row["node"]
        sdk_method = row["sdk_method"]
        for part in [*(v for v in node if not v.startswith("{")), sdk_method]:
            if not part.isidentifier() or keyword.iskeyword(part) or part.startswith("_"):
                raise ValueError(f"Invalid Python SDK member: {name}: {part}")
        if set(re.findall(r"\{[^{}]+\}", path)) != {v for v in node if v.startswith("{")}:
            raise ValueError(f"Overlay selectors drift: {name}")
        key = (*("{}" if v.startswith("{") else v for v in node), sdk_method)
        if key in members:
            raise ValueError(f"Overlay SDK member collision: {key}")
        members.add(key)
        (resources if node else methods).add(node[0] if node else sdk_method)
        statuses = sorted(int(code) for code in op["responses"] if code.startswith("2"))
        if statuses != row["success_statuses"]:
            raise ValueError(f"Overlay success statuses drift: {name}")
        params = {p["name"] for p in op.get("parameters", [])}
        if row["workspace_scoped"] != ("X-Workspace-ID" in params):
            raise ValueError(f"Overlay workspace metadata drift: {name}")
        if row["idempotency_key"] != ("Idempotency-Key" in params):
            raise ValueError(f"Overlay idempotency metadata drift: {name}")
        precondition = op.get("x-a13n-if-match")
        if_match = (
            "required" if precondition and precondition["required"] else "conditional" if precondition else "none"
        )
        if row["if_match"] != if_match or bool(precondition) != ("If-Match" in params):
            raise ValueError(f"Overlay conditional request metadata drift: {name}")
        repeat = op.get("x-a13n-safe-repeat", False)
        if repeat:
            retry = "idempotent_keyed_post" if "Idempotency-Key" in params else "safe_repeat_post"
        else:
            retry = "safe_read" if method in {"GET", "HEAD"} and op.get("x-a13n-retry") != "none" else "none"
        if row["retry"] != retry:
            raise ValueError(f"Overlay replay policy drift: {name}")
        if row["pagination"] == "cursor" and (method != "GET" or "cursor" not in params):
            raise ValueError(f"Overlay cursor metadata drift: {name}")
    if resources != set(overlay["top_level_resources"]) or methods != set(overlay["top_level_methods"]):
        raise ValueError("Overlay top-level surface drift")
    return rows


def pascal(name: str) -> str:
    return "".join(word.capitalize() for word in name.strip("{}").split("_"))


@dataclass
class Node:
    segments: tuple[str, ...]
    children: dict[str, "Node"] = field(default_factory=dict)
    operations: dict[str, tuple[str, dict]] = field(default_factory=dict)

    @property
    def name(self) -> str:
        return "".join(map(pascal, self.segments)) or "ServiceResources"

    @property
    def selectors(self) -> dict[str, str]:
        return {s[1:-1]: s[1:-1] for s in self.segments if s.startswith("{")}


def alternatives(node: ast.expr) -> list[str]:
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        return alternatives(node.left) + alternatives(node.right)
    return [ast.unparse(node)]


def lazy_models(output: Path) -> dict[str, str]:
    index = output / "models/__init__.py"
    names = {
        node.name: model.stem
        for model in sorted(index.parent.glob("*.py"))
        if model != index
        for node in ast.parse(model.read_text()).body
        if isinstance(node, ast.ClassDef)
    }
    index.write_text(
        '"""Generated data models, imported only when requested."""\n'
        "from importlib import import_module\nfrom typing import TYPE_CHECKING\n\n"
        f"__all__ = {sorted(names)!r}\n\n"
        "if TYPE_CHECKING:\n"
        + "".join(f"    from .{module} import {name} as {name}\n" for name, module in names.items())
        + f"\n_MODULES = {names!r}\n\n"
        "def __getattr__(name: str):\n"
        "    if name not in _MODULES:\n"
        "        raise AttributeError(name)\n"
        "    value = getattr(import_module(f'.{_MODULES[name]}', __name__), name)\n"
        "    globals()[name] = value\n"
        "    return value\n\n"
        "def __dir__() -> list[str]:\n"
        "    return sorted(__all__)\n"
    )
    return names


def generate_resources(output: Path, rows: dict, document: dict) -> None:
    root = Node(())
    nodes = [root]
    selectors: dict[str, str] = {}
    modules = {p.stem: p for p in (output / "api").rglob("*.py") if p.name != "__init__.py"}
    models = lazy_models(output)
    endpoints = {}
    for operation_id, row in rows.items():
        module = modules[operation_id.replace("__", "_")]
        tree = ast.parse(module.read_text())
        functions = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
        fn = functions["build_request"]
        bound = set(re.findall(r"\{([^{}]+)\}", row["path"]))
        for arg in fn.args.args:
            if arg.arg in bound and arg.annotation:
                selectors[arg.arg] = ast.unparse(arg.annotation)
        endpoints[operation_id] = (module, fn, functions["_parse_response"])
        node = root
        for segment in row["node"]:
            key = "{}" if segment.startswith("{") else segment
            if key not in node.children:
                child = Node((*node.segments, segment))
                node.children[key] = child
                nodes.append(child)
            node = node.children[key]
        node.operations[row["sdk_method"]] = (operation_id, row)

    names = [n.name for n in nodes]
    if len(set(names)) != len(names):
        raise ValueError("Generated resource class name collision")

    imports: set[str] = set()

    def typed(code: str) -> str:
        return re.sub(r"\b[A-Za-z_][A-Za-z_0-9]*\b", lambda m: "wire." + m[0] if m[0] in models else m[0], code)

    def member_lines(name: str, op_id: str, row: dict, raw: bool) -> list[str]:
        module, fn, parser = endpoints[op_id]
        op = document["paths"][row["path"]][row["method"].lower()]
        mod = module.relative_to(output).with_suffix("").as_posix().replace("/", ".")
        endpoint_import = f"        from .{mod.rsplit('.', 1)[0]} import {module.stem} as endpoint\n"
        bound = {segment[1:-1] for segment in row["node"] if segment.startswith("{")}
        args = fn.args
        arguments = [
            *zip(args.args, [None] * (len(args.args) - len(args.defaults)) + list(args.defaults), strict=True),
            *zip(args.kwonlyargs, args.kw_defaults, strict=True),
        ]
        exposed = [(arg, default) for arg, default in arguments if arg.arg not in {"x_workspace_id", *bound}]
        params: list[str] = []
        call_args: list[str] = []
        for argument, default in exposed:
            arg = argument.arg
            annotation = typed(ast.unparse(argument.annotation)) if argument.annotation else "Any"
            if arg == "if_match" and op["x-a13n-if-match"]["required"]:
                annotation, default = "str", None
            if arg == "view" and op_id in {"get_run", "get_thread"}:
                default = ast.parse("wire.ReadView.DETAILED", mode="eval").body
            value = arg
            if op_id == "list_tool_executions" and arg == "kind":
                annotation += " | Literal['external', 'mcp_task', 'shell']"
                value = "wire.ExecutionKind(kind) if isinstance(kind, str) else kind"
            params.append(f"{arg}: {annotation}" + (f" = {ast.unparse(default)}" if default else ""))
            call_args.append(f"{arg}={value}")
        call_args.extend(f"{key}=self._bindings[{key!r}]" for key in sorted(bound))
        device_auth = any("deviceCredential" in requirement for requirement in op.get("security", []))
        if device_auth:
            if op["security"] != [{"deviceCredential": []}] or row["workspace_scoped"] or row["pagination"] != "none":
                raise ValueError(f"Unsupported native device credential policy: {op_id}")
            params.append("device_credential: str")
        sig = "self" if not params else "self, *, " + ", ".join(params)
        request = f"endpoint.build_request({', '.join(call_args)})"
        meta = f"{tuple(row['success_statuses'])!r}, {row['workspace_scoped']}, {row['retry']!r}"
        auth = ", device_credential=device_credential" if device_auth else ""
        async_call = f"await self._client._request({request}, endpoint._parse_response, {meta}{auth})"
        if op_id in STREAMS:
            if raw:
                return [
                    f"    def {name}({sig}) -> AbstractAsyncContextManager[httpx.Response]:",
                    endpoint_import,
                    f"        return self._client._stream({request}, {meta})",
                    "",
                ]
            cls = STREAMS[op_id]
            module_name = "session_streaming" if cls == "SessionStream" else "streaming"
            imports.add(f"    from ..{module_name} import {cls}")
            return [
                f"    def {name}({sig}) -> {cls}:",
                endpoint_import,
                f"        from ..{module_name} import {cls}\n",
                f"        return {cls}(self, {request})",
                "",
            ]

        assert parser.returns is not None
        options = [x for x in alternatives(parser.returns) if x != "ErrorEnvelope"]
        result = typed(" | ".join(options) if options else "None")
        if all("content" not in value for code, value in op["responses"].items() if code.startswith("2")):
            result = "None"
        suffix = "" if raw else ".parsed"
        if not raw and row["pagination"] in {"cursor", "hybrid"}:
            item_types = set()
            for option in options:
                if option not in models:
                    continue
                model = ast.parse((output / "models" / f"{models[option]}.py").read_text())
                for cls in model.body:
                    if not isinstance(cls, ast.ClassDef):
                        continue
                    for f in cls.body:
                        if (
                            isinstance(f, ast.AnnAssign)
                            and isinstance(f.target, ast.Name)
                            and f.target.id == "items"
                            and isinstance(f.annotation, ast.Subscript)
                        ):
                            item_types.update(typed(option) for option in alternatives(f.annotation.slice))
            if not item_types:
                raise ValueError(f"Cursor endpoint missing typed items: {op_id}")
            page_args = [
                "cursor=next_cursor"
                if arg.startswith("cursor=")
                else "anchor=anchor if next_cursor == cursor else OMIT"
                if arg.startswith("anchor=")
                else arg
                for arg in call_args
            ]
            page_request = f"endpoint.build_request({', '.join(page_args)})"
            return [
                f"    def {name}({sig}) -> CursorPage[{result}, {' | '.join(sorted(item_types))}]:",
                endpoint_import,
                "        async def fetch(next_cursor: str | Omit | None):",
                f"            return (await self._client._request({page_request}, endpoint._parse_response, {meta})).parsed",
                "",
                "        return CursorPage(fetch, cursor)",
                "",
            ]
        if op_id == "resume_run" and not raw:
            name = "_resume_wire"
        result_type = f"RawResponse[{result}]" if raw else result
        return [
            f"    async def {name}({sig}) -> {result_type}:",
            endpoint_import,
            f"        return ({async_call}){suffix}",
            "",
        ]

    def render(node: Node, raw: bool) -> str:
        name = node.name
        prefix = "Raw" if raw else ""
        bases = "Resource" if raw or name not in HELPERS else HELPERS[name]
        lines = [f"class {prefix}{name}({bases}):"]
        for method, (op_id, row) in node.operations.items():
            member = member_lines(method, op_id, row, raw)
            # A resource's list method shadows the built-in in its annotations.
            if "list" in node.operations or "list" in node.children:
                member[0] = re.sub(r"\blist\[", "builtins.list[", member[0])
            lines += member
        for key, child in node.children.items():
            if key in node.operations:
                raise ValueError(f"Operation is also a resource: {name}.{key}")
            target = prefix + child.name
            if key == "{}":
                selector = child.segments[-1][1:-1]
                annotation = typed(selectors[selector])
                lines += [
                    f"    def __call__(self, {selector}: {annotation}) -> {target}:",
                    f"        return {target}(self._client, self._bind({selector!r}, {selector}))",
                    "",
                ]
            else:
                lines += [
                    "    @property",
                    f"    def {key}(self) -> {target}:",
                    f"        return {target}(self._client, self._bindings)",
                    "",
                ]
        return "\n".join(lines)

    classes = "\n\n".join(render(node, raw) for raw in (False, True) for node in nodes)
    prelude = '''"""Generated Service resource tree. Do not edit; run make generate."""
from __future__ import annotations
import builtins
import datetime
from contextlib import AbstractAsyncContextManager
from typing import Any, Literal, TYPE_CHECKING
import httpx
from . import models as wire
from .types import File, Omit, OMIT
from .._resources import CursorPage, RawResponse, Resource
from .._interaction import AgentMethods, RunMethods, InboxMethods, ExecutionMethods, McpMethods, AssetMethods, RealtimeMethods

if TYPE_CHECKING:
'''
    (output / "resources.py").write_text(prelude + "\n".join(sorted(imports)) + "\n\n" + classes)
