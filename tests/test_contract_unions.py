"""Exercise generated union readers from the raw HTTP and stream contracts."""

import asyncio
import importlib
import inspect
import json
import re
from datetime import datetime
from pathlib import Path

import httpx
import pytest
from jsonschema import Draft202012Validator

from a13n import types
from a13n.errors import UnexpectedResponseError
from a13n.realtime import ControlFrame, RealtimeConnection

ROOT = Path(__file__).parents[1]
SNAPSHOT = ROOT / "contract/service-100-contract"
DOCS = {
    name: json.loads((SNAPSHOT / ("openapi.json" if name == "http" else f"{name}-stream.schema.json")).read_text())
    for name in ("http", "session", "thread", "realtime")
}
ENDPOINTS = {
    path.stem: ".".join(path.relative_to(ROOT).with_suffix("").parts)
    for path in (ROOT / "a13n/generated/api").glob("*/*.py")
}
# These are the public model aliases, not schema normalization inputs.
NAMES = {
    "Configuration": "ScheduleConfiguration",
    "EntryView": "InboxEntry",
    "RunConfigurationInput-Input": "RunConfigurationInput",
    "RunConfigurationInput-Output": "RunConfigurationOutput",
    "RunOptionsInput-Input": "RunOptionsInput",
    "RunOptionsInput-Output": "RunOptionsOutput",
    "RunView": "Run",
    "SessionView": "Session",
    "Submitted": "SubmissionReceipt",
    "ThreadView": "Thread",
}


def _definitions(source):
    doc = DOCS[source]
    return doc["components"]["schemas"] if source == "http" else doc["$defs"]


def _resolve(source, schema):
    while "$ref" in schema:
        schema = _definitions(source)[schema["$ref"].rsplit("/", 1)[-1]]
    return schema


def _model(source, name):
    if source == "session" and name in {"RunConfigurationInput", "RunOptionsInput"}:
        return getattr(types, name.removesuffix("Input") + "Output")
    candidate = NAMES.get(name, name.replace("-", ""))
    return getattr(types, candidate, None) or (
        getattr(types, candidate + "Output", None) if source == "session" else None
    )


def _walk(node, path=()):
    if not isinstance(node, dict):
        return
    yield path, node
    for key, child in node.get("properties", {}).items():
        yield from _walk(child, (*path, key))
    for key, marker in (("items", 0), ("additionalProperties", "*")):
        if key in node:
            yield from _walk(node[key], (*path, marker))
    for keyword in ("anyOf", "oneOf"):
        for child in node.get(keyword, ()):
            yield from _walk(child, path)


def _unions(node):
    if "discriminator" in node:
        return node["oneOf"]
    options = node.get("anyOf", [])
    return options if sum(branch.get("type") != "null" for branch in options) > 1 else []


def _validator(source, schema):
    doc = DOCS[source]
    namespace = {"components": doc["components"]} if source == "http" else {"$defs": doc["$defs"]}
    return Draft202012Validator({**schema, **namespace})


def _sample(source, schema, *, populated=False):
    schema = _resolve(source, schema)
    if "const" in schema:
        return schema["const"]
    if "enum" in schema:
        return schema["enum"][0]
    if options := schema.get("anyOf") or schema.get("oneOf"):
        null = next((opt for opt in options if opt.get("type") == "null"), None)
        return _sample(source, null or options[0], populated=populated)
    kind = schema.get("type")
    if kind == "object" or "properties" in schema:
        properties = schema.get("properties", {})
        values = {key: _sample(source, properties[key], populated=populated) for key in schema.get("required", ())}
        if "additionalProperties" in schema and isinstance(schema["additionalProperties"], dict) and not values:
            count = max(schema.get("minProperties", 0), int(populated))
            values.update({f"key{i}": _sample(source, schema["additionalProperties"]) for i in range(count)})
        return values
    if kind == "array":
        count = max(schema.get("minItems", 0), int(populated))
        return [_sample(source, schema.get("items", {})) for _ in range(count)]
    if kind == "boolean":
        return True
    if kind in {"integer", "number"}:
        value = max(schema.get("minimum", 0), 1)
        if multiple := schema.get("multipleOf"):
            value = int(-(-value // multiple) * multiple)
        return int(value) if kind == "integer" else float(value)
    if kind == "string":
        formats = {
            "date-time": "2026-01-02T03:04:05+00:00",
            "date": "2026-01-02",
            "time": "03:04:05",
            "uri": "https://fixture.example",
            "uuid": "00000000-0000-4000-8000-000000000000",
            "email": "fixture@example.test",
            "eip-absolute-path": "/workspace",
        }
        if schema.get("format") in formats:
            return formats[schema["format"]]
        pattern = schema.get("pattern")
        size = max(schema.get("minLength", 0), 1)
        if not pattern:
            return "x" * size
        candidates = [
            "x" * size,
            "test",
            "a-b",
            "a.b",
            "a/b",
            "1",
            "1-0",
            "1.25",
            "text",
            "ready",
            "https://fixture.example",
            "mds_fixture",
            "id_" + "0" * 20,
            "upl_" + "0" * 32,
            "sstore_" + "0" * 32,
        ]
        candidates.extend("0" * n for n in (16, 32, 40, 64))
        for candidate in candidates:
            if size <= len(candidate) <= schema.get("maxLength", len(candidate)) and re.search(pattern, candidate):
                return candidate
        raise AssertionError(f"Provide a fixture spelling for {pattern}")
    return None


def _case_sample(source, node, branch, index):
    resolved = _resolve(source, branch)
    value = _sample(source, branch, populated=resolved.get("type") == "array")
    if not isinstance(value, dict):
        return value
    properties = resolved.get("properties", {})
    siblings = [_resolve(source, sibling) for sibling in _unions(node) if sibling is not branch]
    other_keys = set().union(*(sibling.get("properties", {}) for sibling in siblings))
    for key, shape in properties.items():
        if key not in value and (key not in other_keys or "const" in shape):
            value[key] = _sample(source, shape)
    # Several response views share only an envelope. A nonempty page preserves
    # the member evidence which distinguishes their Python representation.
    if not value.get("items") and "items" in properties:
        value["items"] = _sample(source, properties["items"], populated=True)
    if resolved.get("type") == "object" and not properties and isinstance(resolved.get("additionalProperties"), dict):
        value = _sample(source, branch, populated=True)
    if set(properties) == {"width", "height"} and index == 1:
        value = {"width": 321, "height": 321}  # Only viewport accepts odd pixels.
    return value


def _embed(source, schema, path, value):
    if not path:
        return value
    schema = _resolve(source, schema)
    head, *tail = path
    if options := schema.get("anyOf") or schema.get("oneOf"):
        key = "items" if head == 0 else "additionalProperties" if head == "*" else "properties"
        branch = next(option for option in options if key in _resolve(source, option))
        return _embed(source, branch, path, value)
    if head == 0:
        return [_embed(source, schema["items"], tail, value)]
    if head == "*":
        return {"fixture": _embed(source, schema["additionalProperties"], tail, value)}
    parent = _sample(source, schema)
    parent[head] = _embed(source, schema["properties"][head], tail, value)
    return parent


def _subvalue(obj, path):
    for part in path:
        if part == 0:
            obj = obj[0]
        elif part == "*":
            obj = obj.additional_properties["fixture"]
        else:
            obj = getattr(obj, part) if hasattr(obj, part) else getattr(obj, part + "_")
    return obj


def _wire(obj):
    if isinstance(obj, list):
        return [_wire(item) for item in obj]
    return obj.to_dict() if hasattr(obj, "to_dict") else obj


def _expected(source, owner, path, schema, index, value):
    if "$ref" in schema:
        name = schema["$ref"].rsplit("/", 1)[-1]
        if model := _model(source, name):
            return model
    schema = _resolve(source, schema)
    if discriminator := schema.get("discriminator"):
        tag = discriminator["propertyName"]
        selected = {"$ref": discriminator["mapping"][value[tag]]}
        return _expected(source, owner, path, selected, index, value)
    if schema.get("type") == "object" or "enum" in schema:
        field = "".join(part.title().replace("_", "") for part in path if isinstance(part, str))
        model = _model(source, f"{owner}{field}Type{index}")
        if model:
            return model
        raise AssertionError(f"Missing Python model for {owner}.{path} / {schema}")
    return type(value)


def _assert_fidelity(obj, expected):
    assert _wire(obj) == expected


def _component_cases():
    for source in ("http", "session", "thread"):
        for owner, schema in _definitions(source).items():
            for path, node in _walk(schema):
                if options := _unions(node):
                    for index, _ in enumerate(options):
                        yield pytest.param(
                            source, owner, path, node, index, id=f"{source}:{owner}:{'.'.join(map(str, path))}:{index}"
                        )


def _owner(source, name, path):
    definitions = _definitions(source)
    prefix = "#/components/schemas/" if source == "http" else "#/$defs/"
    queue = [(name, path)]
    seen = {name}
    for target, suffix in queue:
        if model := _model(source, target):
            return model, target, suffix
        for candidate, schema in definitions.items():
            if candidate not in seen:
                for field, child in _walk(schema):
                    if child.get("$ref") == prefix + target:
                        queue.append((candidate, (*field, *suffix)))
                        seen.add(candidate)
                        break
    raise AssertionError(f"No generated peer for {source}:{name}")


@pytest.mark.parametrize(("source", "name", "path", "node", "index"), list(_component_cases()))
def test_component_union_selects_exact_branch(source, name, path, node, index):
    branch = _unions(node)[index]
    sample = _case_sample(source, node, branch, index)
    _validator(source, branch).validate(sample)
    if (source, name) == ("session", "ToolsetKey"):
        # The Session contract uses these enum alternatives for JSON map keys;
        # the model intentionally retains the keys as str, not enum instances.
        shape = _definitions(source)["AgentOverride"]["properties"]["toolsets"]["anyOf"][0]
        key_type = shape["propertyNames"]["$ref"].rsplit("/", 1)[-1]
        assert key_type == name
        wire = {"toolsets": {sample: _sample(source, shape["additionalProperties"])}}
        model = types.AgentOverrideOutput.from_dict(wire)
        [key] = model.toolsets.additional_keys
        assert type(key) is str and key == sample
        assert model.to_dict() == wire
        return

    model, owner, field = _owner(source, name, path)
    expected = _expected(source, model.__name__, path, branch, index, sample)
    schema = _definitions(source)[owner]

    def parse(payload):
        return model.from_dict(_embed(source, schema, field, payload))

    result = parse(sample)
    assert type(_subvalue(result, field)) is expected
    _assert_fidelity(_subvalue(result, field), sample)
    assert result.to_dict() == _embed(source, schema, field, sample)
    if isinstance(sample, list) and sample and "$ref" in branch["items"]:
        assert type(_subvalue(result, field)[0]) is _expected(source, name, field, branch["items"], 0, sample[0])
    if isinstance(sample, dict):
        discriminator = node.get("discriminator", {}).get("propertyName")
        if discriminator:
            with pytest.raises(ValueError):
                parse({**sample, discriminator: "future-unknown-discriminator"})
        for required in _resolve(source, branch).get("required", []):
            broken = {key: value for key, value in sample.items() if key != required}
            # Some true unions intentionally permit the smaller overlapping
            # shape. Test missing keys when the raw union has no such branch.
            if not _validator(source, node).is_valid(broken):
                with pytest.raises((ValueError, KeyError)):
                    parse(broken)


def _operation_cases():
    for path, item in DOCS["http"]["paths"].items():
        for op in item.values():
            if not isinstance(op, dict) or "operationId" not in op:
                continue
            candidates = [
                ("request", op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {}))
            ]
            candidates.extend(
                (int(status), response.get("content", {}).get("application/json", {}).get("schema", {}))
                for status, response in op["responses"].items()
                if status.startswith("2")
            )
            candidates.extend(
                (param["name"], param["schema"]) for param in op.get("parameters", []) if param["in"] == "query"
            )
            for target, node in candidates:
                for index, _ in enumerate(_unions(node)):
                    yield pytest.param(path, op, target, node, index, id=f"{op['operationId']}:{target}:{index}")


@pytest.mark.parametrize(("path", "op", "target", "node", "index"), list(_operation_cases()))
def test_operation_wire_union_selects_exact_branch(path, op, target, node, index):
    branch = _unions(node)[index]
    sample = _case_sample("http", node, branch, index)
    _validator("http", branch).validate(sample)
    endpoint = importlib.import_module(ENDPOINTS[op["operationId"].replace("__", "_")])
    if isinstance(target, int):
        expected = _expected("http", "", (), branch, index, sample)
        result = endpoint._parse_response(httpx.Response(target, json=sample))
        assert type(result) is expected
        _assert_fidelity(result, sample)
        return

    if sample is None:
        # Nullable query values use omission on the HTTP wire.
        return
    params = inspect.signature(endpoint.build_request).parameters
    supplied = {}
    for parameter in op.get("parameters", ()):
        if parameter["in"] == "path":
            supplied[parameter["name"]] = _sample("http", parameter["schema"])
    for key, parameter in params.items():
        if parameter.default is parameter.empty and key not in supplied:
            supplied[key] = (
                datetime.fromisoformat("2026-01-02T03:04:05+00:00")
                if parameter.annotation is datetime or parameter.annotation == "datetime.datetime"
                else "fixture"
            )
    if target == "request":
        model = _expected("http", "", (), branch, index, sample)
        instance = model.from_dict(sample)
        assert type(instance) is model
        assert endpoint.build_request(**{**supplied, "body": instance})["json"] == sample
        if discriminator := node.get("discriminator"):
            with pytest.raises(ValueError):
                model.from_dict({**sample, discriminator["propertyName"]: "future-unknown-discriminator"})
            for required in _resolve("http", branch).get("required", []):
                with pytest.raises((ValueError, KeyError)):
                    model.from_dict({key: value for key, value in sample.items() if key != required})
    else:
        request = endpoint.build_request(**{**supplied, target: sample})
        assert request["params"][target] == sample


def test_realtime_unions_keep_their_handwritten_frame_representation():
    defs = _definitions("realtime")
    node = defs["LimitReason"]
    connection = object.__new__(RealtimeConnection)
    for branch in node["anyOf"]:
        reason = _sample("realtime", branch)
        raw = {"type": "ending", "reason": reason}
        parsed = connection._parse(json.dumps(raw))
        assert type(parsed) is ControlFrame and parsed.raw == raw
    with pytest.raises(UnexpectedResponseError):
        connection._parse(json.dumps({**raw, "reason": "unknown-limit-reason"}))
    with pytest.raises(UnexpectedResponseError):
        connection._parse('{"type":"ending"}')

    sent = []

    class Socket:
        async def send(self, value):
            sent.append(json.loads(value))

    connection._ws = Socket()
    node = defs["MessageInput"]
    for branch in node["anyOf"]:
        fields = {
            **node["properties"],
            **{name: {**node["properties"][name], **shape} for name, shape in branch["properties"].items()},
        }
        sample = _sample("realtime", {"properties": fields, "required": branch["required"]})
        asyncio.run(connection.input(**sample))
        wire = sent.pop()
        assert type(wire) is dict and all(wire[key] == value for key, value in sample.items())
        _validator("realtime", node).validate(wire)
    assert not _validator("realtime", node).is_valid({"type": "input"})


def _literal_cases():
    for source in ("http", "session", "thread"):
        for owner, schema in _definitions(source).items():
            if not _model(source, owner):
                continue  # Union aliases are exercised through their concrete branch models.
            for path, container in _walk(schema):
                for field, rule in container.get("properties", {}).items():
                    literal = _resolve(source, rule)
                    if "const" in literal or len(literal.get("enum", [])) == 1:
                        yield pytest.param(
                            source,
                            owner,
                            (*path, field),
                            literal,
                            id=f"{source}:{owner}:{'.'.join(map(str, (*path, field)))}",
                        )


@pytest.mark.parametrize(("source", "owner", "field", "literal"), list(_literal_cases()))
def test_all_model_literal_fields_validate_before_construction(source, owner, field, literal):
    model = _model(source, owner)
    schema = _definitions(source)[owner]
    const = literal.get("const", literal.get("enum", [None])[0])
    value = _embed(source, schema, field, const)
    assert model.from_dict(value).to_dict() == value
    wrong = "unknown-literal" if isinstance(const, str) else not const
    with pytest.raises(ValueError):
        model.from_dict(_embed(source, schema, field, wrong))


def test_run_pending_conveniences_preserve_active_and_historical_calls():
    schemas = _definitions("http")
    for name, expected in (("Pending", types.Pending), ("HistoricalDesktopPending", types.HistoricalDesktopPending)):
        pending = _sample("http", schemas[name])
        pending["approvals"] = [_sample("http", schemas["PendingCall"])]
        pending["calls"] = [_sample("http", schemas["PendingCall"])]
        wire = _embed("http", schemas["RunView"], ("pending",), pending)
        run = types.Run.from_dict(wire)
        assert type(run.pending) is expected
        [approval] = run.pending_approvals
        [call] = run.pending_calls
        assert type(approval) is types.PendingCall and approval is run.pending.approvals[0]
        assert type(call) is types.PendingCall and call is run.pending.calls[0]
        assert run.to_dict() == wire
    with pytest.raises(ValueError):
        types.Run.from_dict({**wire, "pending": {**pending, "desktop_control_id": 42}})
