"""Generate the Python SDK from its pinned local Service contract.

Generation does not import, check out, or execute the Service.
"""

import argparse
import ast
import json
import re
import shutil
import subprocess
import tempfile
from copy import deepcopy
from pathlib import Path
from typing import Any

if __name__ == "__main__":
    from resources import EXCLUDED, generate_resources, validate_overlay
    from unions import MARKER, annotate_unions, clean_annotations, write_metadata
else:
    from codegen.resources import EXCLUDED, generate_resources, validate_overlay
    from codegen.unions import MARKER, annotate_unions, clean_annotations, write_metadata

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "codegen"
TARGET = ROOT / "a13n/generated"
SNAPSHOT = ROOT / "contract/service-100-contract"
OVERLAY = ROOT / "contract/sdk-overlay.json"

# Append new optional properties to preserve existing positional constructors.
AGENT_CONFIG_ADDITIONS = ("compaction_model", "private_network_access", "reference_duplicate_images")
AGENT_OVERRIDE_ADDITIONS = ("compaction_model", "reference_duplicate_images")
POSITIONAL_ADDITIONS = {
    "AgentConfig-Input": AGENT_CONFIG_ADDITIONS,
    "AgentConfig-Output": AGENT_CONFIG_ADDITIONS,
    "AgentOverride-Input": AGENT_OVERRIDE_ADDITIONS,
    "AgentOverride-Output": AGENT_OVERRIDE_ADDITIONS,
    "FilePathTrigger": ("alias",),
    "OccurrenceSnapshot": ("environment_paths",),
    "RunConfiguration-Input": ("private_network_access",),
    "RunConfiguration-Output": ("private_network_access",),
    "Session": ("private_network_access",),
    "SessionCreate": ("private_network_access",),
    "SessionUpdate": ("private_network_access",),
    "Span": (
        "cost_details",
        "environment",
        "model_parameters",
        "release",
        "session_id",
        "session_url",
        "tags",
        "time_to_first_token_seconds",
        "trace_name",
        "user_id",
        "version",
    ),
    "SpanOverview": ("time_to_first_token_seconds",),
    "SpanSummary": ("time_to_first_token_seconds",),
}


def run(*args: str, cwd: Path = ROOT) -> None:
    subprocess.run(args, cwd=cwd, check=True)


def prepare(document: dict, merges: dict[str, dict[str, str]]) -> dict:
    """Generator-only annotations; the published 3.1 contract stays unchanged."""
    document = json.loads(json.dumps(document))
    schemas = document["components"]["schemas"]

    def strip_defaults(schema: dict) -> None:
        schema.pop("default", None)
        if len(schema.get("enum", ())) == 1 and schema["enum"][0] is not None:
            schema["const"] = schema.pop("enum")[0]
        for keyword in ("properties", "patternProperties", "$defs"):
            for child in schema.get(keyword, {}).values():
                strip_defaults(child)
        for keyword in ("items", "additionalProperties", "not"):
            child = schema.get(keyword)
            if isinstance(child, dict):
                strip_defaults(child)
        for keyword in ("anyOf", "oneOf", "allOf", "prefixItems"):
            for child in schema.get(keyword, []):
                strip_defaults(child)

    # The official overlay owns merges of equivalent input/output models.
    renames = {
        "RunView": "Run",
        "ThreadView": "Thread",
        "EntryView": "InboxEntry",
        "SessionView": "Session",
        "Submitted": "SubmissionReceipt",
    }
    # The Service now distinguishes echoed invocation input from the effective
    # run snapshot. Keep the v1.x Python output classes for both response sites.
    # Only the new private_network_access property needs a wider response type.
    if "RunOptionsInput-Output" in schemas:
        for name in ("RunConfiguration", "RunOptions"):
            output = f"{name}Input-Output"
            projected = deepcopy(schemas[name])
            echoed = deepcopy(schemas[output])
            for shape in (projected, echoed):
                shape.pop("title", None)
                shape.pop("description", None)
                strip_defaults(shape)
            properties = projected["properties"]
            if name == "RunConfiguration":
                properties["private_network_access"] = {
                    "anyOf": [properties["private_network_access"], {"type": "null"}]
                }
            else:
                for branch in properties["configuration"]["anyOf"]:
                    if branch.get("$ref") == "#/components/schemas/RunConfiguration":
                        branch["$ref"] = "#/components/schemas/RunConfigurationInput-Output"
            if projected != echoed:
                raise ValueError(f"Run output models differ beyond the SDK compatibility projection: {name}")
            schemas[name] = {"$ref": f"#/components/schemas/{output}"}
            renames[f"{name}Input-Input"] = f"{name}-Input"
            renames[output] = f"{name}-Output"

    for name, merge in merges.items():
        input_name, output_name = merge["input"], merge["output"]
        if name in schemas or input_name not in schemas or output_name not in schemas:
            raise ValueError(f"Invalid model merge: {name}")
        if schemas[input_name] != schemas[output_name]:
            raise ValueError(f"Model merge would discard direction-specific validation: {name}")
        schemas.pop(output_name)
        renames[input_name] = renames[output_name] = name
    for old, new in renames.items():
        if old in schemas:
            schemas[new] = schemas.pop(old)
            schemas[new]["title"] = new

    # A component that is only a $ref has no independent model shape. Follow
    # the reference so the client generator does not emit a duplicate class.
    for name, schema in list(schemas.items()):
        if schema.keys() == {"$ref"} and schema["$ref"].startswith("#/components/schemas/"):
            renames[name] = schema["$ref"].rsplit("/", 1)[1]
            schemas.pop(name)

    def rewrite(value: Any) -> Any:
        if isinstance(value, dict):
            return {key: rewrite(child) for key, child in value.items()}
        if isinstance(value, list):
            return [rewrite(child) for child in value]
        if isinstance(value, str) and value.startswith("#/components/schemas/"):
            name = value.split("/")[-1]
            while name in renames:
                name = renames[name]
            return "#/components/schemas/" + name
        return value

    schemas["Run"]["properties"]["labels"]["title"] = "ResourceLabels"
    document = rewrite(document)
    schemas = document["components"]["schemas"]

    # Keep the filesystem entry enum distinct from the inbox EntryKind.
    if "Entry" in schemas:
        kind = schemas["Entry"]["properties"]["kind"]
        if "enum" in kind:
            schemas["FileEntryKind"] = {**kind, "title": "FileEntryKind"}
            schemas["Entry"]["properties"]["kind"] = {"$ref": "#/components/schemas/FileEntryKind"}

    for name, schema in schemas.items():
        strip_defaults(schema)
        # Pydantic gives its distinct input/output components the same title;
        # the generator otherwise collides their names and drops response refs.
        if name.endswith(("-Input", "-Output")) or name == "ToolSearchConfig":
            schema.pop("title", None)
        if name in {"UsageLimits-Input", "UsageLimits-Output"} and schema.get("additionalProperties") is False:
            # Preserve the public SDK v1.0.0 additional_properties mapping;
            # Service remains authoritative for validating input fields.
            del schema["additionalProperties"]
        if name in {"CredentialCreate", "CredentialRotation"} and "secret_ref" in schema.get("properties", {}):
            if schema.pop("oneOf", None) != [{"required": ["value"]}, {"required": ["secret_ref"]}]:
                raise ValueError(f"Unsupported credential source schema: {name}")
            # A required-only oneOf becomes a union of untyped values in the
            # generator, hiding the model's actual properties. Keep the object
            # and apply the exclusive choice in its generated serializer.
            properties = schema["properties"]
            schema["properties"] = {"value": properties["value"], **properties}
        for field in POSITIONAL_ADDITIONS.get(name, ()):
            if field in schema["properties"] and field not in schema.get("required", ()):
                schema["properties"][field] = schema["properties"].pop(field)
        if name == "UploadCreate":
            file_part = schema["properties"]["file"]
            if file_part.get("contentMediaType") != "application/octet-stream" or file_part.get("type") != "string":
                raise ValueError("Unsupported Service upload part schema")
            file_part["format"] = "binary"

    def visit(value: object) -> None:
        if isinstance(value, dict):
            if isinstance(value.get("schema"), dict):
                strip_defaults(value["schema"])
            for child in list(value.values()):
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(document)
    # The nullable list filter repeats BudgetScope inline. Use the same public
    # enum as BudgetCreate and Budget when the frozen definitions match.
    budget_list = document["paths"].get("/api/v1/budgets", {}).get("get", {})
    for parameter in budget_list.get("parameters", []):
        if parameter.get("in") == "query" and parameter.get("name") == "scope":
            branches = parameter["schema"]["anyOf"]
            [index] = [i for i, branch in enumerate(branches) if branch == schemas["BudgetScope"]]
            branches[index] = {"$ref": "#/components/schemas/BudgetScope"}
    for operations in document["paths"].values():
        for operation in operations.values():
            if not isinstance(operation, dict) or "responses" not in operation:
                continue
            for response in operation["responses"].values():
                if not isinstance(response, dict):
                    continue
                content = response.get("content", {})
                if content.get("*/*"):
                    content["application/octet-stream"] = content.pop("*/*")
                if content and all(media.startswith("image/") and not entry for media, entry in content.items()):
                    response["content"] = {
                        "application/octet-stream": {"schema": {"type": "string", "format": "binary"}}
                    }
                    continue
                if content and all(
                    entry.get("schema") == {"type": "string", "format": "binary"} for entry in content.values()
                ):
                    # All declared representations are raw bytes. Response headers
                    # retain the actual media type; the parser needs one File shape.
                    response["content"] = {"application/octet-stream": next(iter(content.values()))}
            request = operation.get("requestBody", {})
            content = request.get("content", {})
            if len(content) > 1 and all(
                entry.get("schema") == {"type": "string", "format": "binary"} for entry in content.values()
            ):
                # Generate one File parameter; restore all declared media choices
                # in build_request rather than silently choosing one wire format.
                request["content"] = {"application/octet-stream": next(iter(content.values()))}
    return document


def with_session_models(document: dict, session: dict) -> dict:
    """Project Session-only definitions into the existing generated model owner."""
    document = json.loads(json.dumps(document))
    schemas = document["components"]["schemas"]
    definitions = session["$defs"]
    names = {
        name: name if name in schemas else name + "-Output" if name + "-Output" in schemas else name
        for name in definitions
    }

    # Schedule stream configuration and observability HTTP configuration are
    # distinct contracts whose standalone exports share a short name.
    if "Configuration" in names:
        names["Configuration"] = "ScheduleConfiguration"

    def project(value: object, *, annotations: bool = True) -> object:
        if isinstance(value, dict):
            return {
                key: project(child, annotations=annotations)
                for key, child in value.items()
                if annotations or key not in {"title", "default"}
            }
        if isinstance(value, list):
            return [project(child, annotations=annotations) for child in value]
        if isinstance(value, str) and value.startswith("#/$defs/"):
            return "#/components/schemas/" + names[value.removeprefix("#/$defs/")]
        return value

    for name, schema in definitions.items():
        target = names[name]
        if target in schemas:
            if project(schema, annotations=False) != project(schemas[target], annotations=False):
                raise ValueError(f"Session and OpenAPI disagree on shared model: {name}")
        else:
            projected = project(schema)
            if target != name and isinstance(projected, dict):
                projected["title"] = target
            schemas[target] = projected
    return document


def with_realtime_overlay_models(document: dict, realtime: dict) -> dict:
    """Reuse the generated model owner for the typed realtime overlay payload."""
    schemas = document["components"]["schemas"]
    definitions = realtime["$defs"]
    frame_name = realtime["server_frames"]["desktop_overlay"]["$ref"].removeprefix("#/$defs/")
    added: set[str] = set()

    def project(value: Any) -> Any:
        if isinstance(value, dict):
            return {key: project(child) for key, child in value.items()}
        if isinstance(value, list):
            return [project(child) for child in value]
        if isinstance(value, str) and value.startswith("#/$defs/"):
            name = value.removeprefix("#/$defs/")
            if name not in added:
                if name in schemas:
                    raise ValueError(f"Realtime and HTTP/Session models share a name: {name}")
                added.add(name)
                schemas[name] = project(definitions[name])
            return f"#/components/schemas/{name}"
        return value

    # realtime.py owns the frame wrapper and retains its raw payload.
    project(definitions[frame_name]["properties"]["snapshot"])
    return document


def project_boolean_consts(value: object) -> None:
    """Select openapi-python-client's const parser, which checks type before const."""
    if isinstance(value, dict):
        if value.get("type") == "boolean" and isinstance(value.get("const"), bool):
            del value["type"]  # A boolean const already restricts the value and its type.
        for child in value.values():
            project_boolean_consts(child)
    elif isinstance(value, list):
        for child in value:
            project_boolean_consts(child)


def project_operations(document: dict) -> dict:
    """Omit provider protocol endpoints from callable bindings without changing the contract."""
    document = json.loads(json.dumps(document))
    excluded = EXCLUDED
    methods = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
    for path, item in list(document["paths"].items()):
        removed = False
        for method in methods:
            if item.get(method, {}).get("operationId") in excluded:
                del item[method]
                removed = True
        if removed and not methods.intersection(item):
            del document["paths"][path]
    return document


def generate(document: dict, work: Path, session: bytes, overlay: dict) -> Path:
    rows = validate_overlay(document, overlay)
    document = project_operations(document)
    source = work / "openapi.json"
    realtime = (SNAPSHOT / "realtime-stream.schema.json").read_bytes()
    models = with_realtime_overlay_models(with_session_models(document, json.loads(session)), json.loads(realtime))
    projected = prepare(models, overlay["schema_merges"])
    policies, shapes = annotate_unions(projected)
    project_boolean_consts(projected)
    source.write_text(json.dumps(projected))
    output = work / "output"
    run(
        "uv",
        "tool",
        "run",
        "--from",
        "openapi-python-client==0.29.1",
        "openapi-python-client",
        "generate",
        "--fail-on-warning",
        "--path",
        str(source),
        "--output-path",
        str(output),
        "--meta",
        "none",
        "--config",
        str(CONFIG / "config.yaml"),
        "--custom-template-path",
        str(CONFIG / "templates"),
    )
    binary_media = {
        operation["operationId"].replace("__", "_"): tuple(content)
        for operations in document["paths"].values()
        for operation in operations.values()
        if isinstance(operation, dict) and "operationId" in operation
        if (content := operation.get("requestBody", {}).get("content", {}))
        and len(content) > 1
        and all(entry.get("schema") == {"type": "string", "format": "binary"} for entry in content.values())
    }
    for path in output.rglob("*.py"):
        text = path.read_text()
        text = re.sub(r"\bUNSET\b", "OMIT", text)
        text = re.sub(r"\bUnset\b", "Omit", text)
        # Secret material remains available for wire serialization; model reprs
        # carry no field values, including nested credentials and tickets.
        text = text.replace("@_attrs_define\n", "@_attrs_define(repr=False)\n").replace(
            "@define\n", "@define(repr=False)\n"
        )
        if path.name == "recipe_overrides.py":
            branch = "        elif isinstance(self.volumes, list):\n"
            first = text.index(branch)
            start = text.index(branch, first + len(branch))
            end = text.index("        field_dict: dict[str, Any] = {}", start)
            text = text[:first] + "        else:\n" + text[first + len(branch) : start] + "\n" + text[end:]
        if path.parent.name == "models":
            text = model_helpers(text, projected["components"]["schemas"])
        if "api" in path.relative_to(output).parts and path.name != "__init__.py":
            text = endpoint_code(text, binary_media.get(path.stem))
        try:
            path.write_text(clean_annotations(text, policies))
        except ValueError as exc:
            raise ValueError(f"{path.relative_to(output)}: {exc}") from exc
    write_metadata(output / "union_metadata.py", policies, shapes)
    (output / "__init__.py").write_text('"""Internal generated Service bindings."""\n')
    (output / "client.py").unlink()
    (output / "errors.py").unlink()
    generate_resources(output, rows, document)
    (output / "session-stream.schema.json").write_bytes(session)
    (output / "realtime-stream.schema.json").write_bytes(realtime)
    (output / "thread-stream.schema.json").write_bytes((SNAPSHOT / "thread-stream.schema.json").read_bytes())
    rate_headers = document["components"]["responses"]["RateLimited"]["headers"]
    retry_after = next(name for name in rate_headers if name.lower() == "retry-after")
    device_credential = document["components"]["securitySchemes"]["deviceCredential"]
    if (device_credential.get("type"), device_credential.get("in")) != ("apiKey", "header"):
        raise ValueError("Unsupported deviceCredential security scheme")
    (output / "http_metadata.py").write_text(
        f"RETRY_AFTER_HEADER = {retry_after!r}\nDEVICE_CREDENTIAL_HEADER = {device_credential['name']!r}\n"
    )
    run(
        "uv",
        "tool",
        "run",
        "--from",
        "ruff==0.16.3",
        "ruff",
        "check",
        "--fix",
        "--unsafe-fixes",
        "--config",
        str(ROOT / "pyproject.toml"),
        str(output),
    )
    run(
        "uv",
        "tool",
        "run",
        "--from",
        "ruff==0.16.3",
        "ruff",
        "format",
        "--config",
        str(ROOT / "pyproject.toml"),
        str(output),
    )
    # Tool-local caches are not part of the generated package.
    for cache in output.rglob(".ruff_cache"):
        shutil.rmtree(cache)
    return output


def endpoint_code(text: str, binary_media: tuple[str, ...] | None) -> str:
    """Keep typed builders and success parsers; Client owns dispatch and errors."""
    tree = ast.parse(text)
    lines = text.splitlines(keepends=True)
    parts = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    builder = parts["_get_kwargs"]
    parser = parts["_parse_response"]
    # Error responses are parsed by the Client before invoking this function.
    # Preserve each generated success branch, including valid 204/JSON null.
    statements = [
        n
        for n in parser.body
        if isinstance(n, ast.If)
        and isinstance(n.test, ast.Compare)
        and isinstance(n.test.comparators[0], ast.Constant)
        and isinstance(n.test.comparators[0].value, int)
        and 200 <= n.test.comparators[0].value < 300
    ]
    assert parser.returns is not None
    annotation = ast.unparse(parser.returns)
    options = annotation.split(" | ")
    result = " | ".join(opt for opt in options if opt != "ErrorEnvelope") or "None"
    kept = "".join(lines[: builder.lineno - 1] + lines[builder.lineno - 1 : builder.end_lineno])
    kept = kept.replace("_get_kwargs", "build_request")
    kept = kept.replace('    headers["Content-Type"] = "multipart/form-data; boundary=+++"\n', "")
    # Parameter enums are string-valued, including previously unseen wire values.
    kept = re.sub(r"(= )(\w+)\.value\b", r"\1str(\2)", kept)
    kept = re.sub(
        r"if not isinstance\((\w+), Omit\):\n( +headers\[)",
        r"if \1 is not None and not isinstance(\1, Omit):\n\2",
        kept,
    )
    if binary_media is not None:
        kept = kept.replace(
            '    headers["Content-Type"] = "application/octet-stream"', '    headers["Content-Type"] = body.mime_type'
        )
    if '_kwargs["content"] = body.payload' in kept:
        kept = "from ...._binary import file_chunks\n" + kept
        kept = kept.replace('_kwargs["content"] = body.payload', '_kwargs["content"] = file_chunks(body.payload)')
    body = "".join("".join(lines[n.lineno - 1 : n.end_lineno]) + "\n" for n in statements)
    fallback = '    raise ValueError("No parser for accepted status")\n' if statements else "    return None\n"
    # Keep the parser's original name for signature extraction by resources.py.
    return kept + f"\n\ndef _parse_response(response: httpx.Response) -> {result}:\n{body}{fallback}"


def model_helpers(text: str, schemas: dict) -> str:
    cls = next((node for node in ast.parse(text).body if isinstance(node, ast.ClassDef)), None)
    if cls is None:
        return text
    properties = schemas.get(cls.name, {}).get("properties", {})
    key = "key" if cls.name == "Model" else "id"
    if key in properties and properties.get("version", {}).get("type") == "integer":
        text += f"\n    @property\n    def etag(self) -> str:\n        return f'\"{{self.{key}}}:{{self.version}}\"'\n"
    if cls.name == "Credential" and "secret_store_id" in properties:
        # A 1.1 Credential has no source fields; it always used an inline value.
        defaults = {"secret_store_id": "None", "source": "CredentialSource.INLINE"}
        text, fields = re.subn(
            r"(?m)^(    (secret_store_id|source): [^=\n]+)$",
            lambda match: f"{match[1]} = _attrs_field(default={defaults[match[2]]}, kw_only=True)",
            text,
        )
        if fields != len(defaults):
            raise ValueError("Credential source fields could not be made keyword-only")
        text = text.replace('d.pop("secret_store_id")', 'd.pop("secret_store_id", None)').replace(
            'd.pop("source")', 'd.pop("source", CredentialSource.INLINE.value)'
        )
        if "from attrs import field as _attrs_field" not in text:
            text = text.replace(
                "from attrs import define as _attrs_define",
                "from attrs import define as _attrs_define\nfrom attrs import field as _attrs_field",
            )
    if cls.name in {
        "Approve",
        "Deny",
        "Returned",
        "Failed",
        "TextPart",
        "UrlPart",
        "AssetPart",
        "JsonPart",
        "SuccessfulResponse",
        "FailedResponse",
    }:
        text = re.sub(
            r"""(?m)^    (action|status|type_): Literal\[(['"][^"']+['"])\]$""",
            r"    \1: Literal[\2] = _attrs_field(default=\2, kw_only=True)",
            text,
        )
        if "from attrs import field as _attrs_field" not in text:
            text = text.replace(
                "from attrs import define as _attrs_define",
                "from attrs import define as _attrs_define\nfrom attrs import field as _attrs_field",
            )
    if cls.name in {"CredentialCreate", "CredentialRotation"} and "secret_ref" in properties:
        text = text.replace(
            "    def to_dict(self) -> dict[str, Any]:\n",
            "    def to_dict(self) -> dict[str, Any]:\n"
            "        if isinstance(self.value, Omit) == isinstance(self.secret_ref, Omit):\n"
            '            raise ValueError("Exactly one of value or secret_ref must be provided")\n'
            "        if self.value is None or self.secret_ref is None:\n"
            '            raise ValueError("Credential sources cannot be null")\n',
        )
        # Omit is a type, not a singleton; a copied request can carry fresh instances.
        text = re.sub(
            r"(?m)^        if (value|secret_ref|description) is not OMIT:$",
            r"        if not isinstance(\1, Omit):",
            text,
        )
    if cls.name in {"BudgetCreate", "BudgetUpdate"}:
        # Keep invalid untyped callers from emitting JSON null for Budget PATCH
        # fields or a JSON boolean for the numeric/string limit union.
        non_nullable = [
            name
            for name, schema in properties.items()
            if not any(option.get("type") == "null" for option in schema.get("anyOf", ()))
        ]
        encode_checks = "".join(
            f'        if self.{name} is None:\n            raise ValueError("{name} cannot be null")\n'
            for name in non_nullable
        )
        text = text.replace(
            "    def to_dict(self) -> dict[str, Any]:\n",
            "    def to_dict(self) -> dict[str, Any]:\n"
            + encode_checks
            + '        if isinstance(self.limit_amount, bool):\n            raise ValueError("limit_amount cannot be a boolean")\n',
        )
        if cls.name == "BudgetUpdate":
            text = text.replace(
                "        d = dict(src_dict)\n",
                f"        for field in {tuple(non_nullable)!r}:\n"
                "            if src_dict.get(field, OMIT) is None:\n"
                '                raise ValueError(f"{field} cannot be null")\n'
                "        d = dict(src_dict)\n",
            )
    false_const_unions = {
        name: schema["description"].rsplit(MARKER, 1)[1].removesuffix("]")
        for name, schema in properties.items()
        if any(branch.get("const") is False for branch in schema.get("anyOf", ()))
        and MARKER in schema.get("description", "")
    }
    if false_const_unions:
        # Reuse the decode-side policy on the serialized values. JSON false
        # has a distinct type from 0, even though Python compares them equal.
        checks = "".join(
            f"        if {name!r} in field_dict:\n            choose_union(field_dict[{name!r}], {policy!r})\n"
            for name, policy in false_const_unions.items()
        )
        text = text.replace(
            "        return field_dict\n",
            "        from a13n._union import choose_union\n\n" + checks + "\n        return field_dict\n",
        )
    if cls.name == "MemoryFileState":
        text += "\n    @property\n    def etag(self) -> str | None:\n        return self.file.etag if self.file is not None else None\n"
    if cls.name == "Run":
        text = text.replace("if TYPE_CHECKING:\n", "if TYPE_CHECKING:\n  from .pending_call import PendingCall\n", 1)
        text += """
    @property
    def text(self) -> str | None:
        return self.output if isinstance(self.output, str) else None

    def output_as[T](self, model: type[T]) -> T:
        from pydantic import TypeAdapter

        return TypeAdapter(model).validate_python(self.output)

    @property
    def pending_approvals(self) -> list[PendingCall]:
        from .historical_desktop_pending import HistoricalDesktopPending
        from .pending import Pending

        return self.pending.approvals if isinstance(self.pending, (Pending, HistoricalDesktopPending)) else []

    @property
    def pending_calls(self) -> list[PendingCall]:
        from .historical_desktop_pending import HistoricalDesktopPending
        from .pending import Pending

        return self.pending.calls if isinstance(self.pending, (Pending, HistoricalDesktopPending)) else []
"""
    return text


def install(output: Path, target: Path) -> None:
    # Only generator-owned directories are replaced, including removed schemas.
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(output, target)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail when the committed bindings differ from generation")
    check = parser.parse_args().check
    document = json.loads((SNAPSHOT / "openapi.json").read_text())
    overlay = json.loads(OVERLAY.read_text())
    with tempfile.TemporaryDirectory(prefix="a13n-codegen-", dir=ROOT / "codegen") as temp:
        session = (SNAPSHOT / "session-stream.schema.json").read_bytes()
        output = generate(document, Path(temp), session, overlay)
        if not check:
            install(output, TARGET)
            return

        def files(directory: Path) -> dict[Path, bytes]:
            return {
                path.relative_to(directory): path.read_bytes()
                for path in directory.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
            }

        current, rebuilt = files(TARGET), files(output)
        if changed := sorted(
            path for path in current.keys() | rebuilt.keys() if current.get(path) != rebuilt.get(path)
        ):
            parser.exit(1, "Generated SDK drift:\n" + "\n".join(str(path) for path in changed) + "\n")
        print("Generated SDK matches the pinned contract")


if __name__ == "__main__":
    main()
