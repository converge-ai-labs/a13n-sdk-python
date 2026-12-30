import ast
import asyncio
import inspect
import json
from collections import Counter
from copy import deepcopy
from pathlib import Path

import pytest

from a13n import Client, types
from a13n.generated.types import OMIT
from codegen.generate import SNAPSHOT, prepare, project_operations, with_session_models
from codegen.resources import validate_overlay

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = json.loads((SNAPSHOT / "openapi.json").read_bytes())
OVERLAY = json.loads((ROOT / "contract/sdk-overlay.json").read_bytes())
OPERATIONS = OVERLAY["operations"]


def test_operations_have_unique_overlay_and_policy():
    rows = validate_overlay(DOCUMENT, OVERLAY)
    assert len(rows) == 472 and len(OVERLAY["excluded"]) == 4
    assert OVERLAY["schema_merges"] == {}
    counts = Counter(row["pagination"] for row in rows.values())
    assert counts == {"cursor": 83, "hybrid": 1, "ordinal": 1, "none": 387}
    projected = project_operations(DOCUMENT)
    assert not any(
        op["operationId"] in OVERLAY["excluded"] for item in projected["paths"].values() for op in item.values()
    )


@pytest.fixture(scope="module")
def generated_client():
    client = Client.public("https://example.invalid")
    yield client
    asyncio.run(client.aclose())


@pytest.mark.parametrize("name", list(OPERATIONS))
def test_every_operation_has_one_callable_binding_and_required_conditions(name, generated_client):
    row = OPERATIONS[name]
    client = generated_client
    for view in (client, client.with_raw_response):
        node = view
        for segment in row["node"]:
            node = node("test") if segment.startswith("{") else getattr(node, segment)
        method = getattr(node, row["sdk_method"])
        signature = inspect.signature(method)
        assert "x_workspace_id" not in signature.parameters
        if row["if_match"] != "none":
            assert (signature.parameters["if_match"].default is inspect.Parameter.empty) == (
                row["if_match"] == "required"
            )
        if row["pagination"] == "ordinal":
            assert "cursor" not in signature.parameters and {"before", "after", "limit"} <= signature.parameters.keys()
        if row["pagination"] == "cursor" and view is client:
            assert not inspect.iscoroutinefunction(method)
        assert callable(method)


def test_overlay_generation_rejects_unmapped_operation_and_collisions():
    changed = {**OVERLAY, "operations": dict(OPERATIONS)}
    changed["operations"].pop("health")
    with pytest.raises(ValueError, match="coverage"):
        validate_overlay(DOCUMENT, changed)
    changed["operations"]["health"] = {**OPERATIONS["health"], "sdk_method": "ready"}
    with pytest.raises(ValueError, match="collision"):
        validate_overlay(DOCUMENT, changed)


def test_preserve_directional_models_not_merged_by_the_service_overlay():
    source = DOCUMENT["components"]["schemas"]
    before = json.dumps(DOCUMENT)
    prepared = prepare(
        with_session_models(DOCUMENT, json.loads((SNAPSHOT / "session-stream.schema.json").read_bytes())),
        OVERLAY["schema_merges"],
    )
    projection = prepared["components"]["schemas"]
    names = {
        key.removesuffix("-Input")
        for key in source
        if key.endswith("-Input") and key.removesuffix("-Input") + "-Output" in source
    }
    assert len(names) == 23
    for name in names:
        assert name not in projection
        public_name = {"RunOptionsInput": "RunOptions", "RunConfigurationInput": "RunConfiguration"}.get(name, name)
        for direction in ("Input", "Output"):
            key = f"{name}-{direction}"
            if source[key].keys() == {"$ref"}:
                assert key not in projection  # A pure reference has no separate model shape.
                continue
            assert f"{public_name}-{direction}" in projection
            if source[key].get("type") == "object":
                assert f"{public_name}{direction}" in dir(types)
    assert json.dumps(DOCUMENT) == before
    assert not hasattr(types, "RunView") and not hasattr(types, "Submitted")
    for path in (ROOT / "a13n/generated/api").rglob("*.py"):
        assert all(
            not node.name.startswith(("sync", "asyncio"))
            for node in ast.parse(path.read_text()).body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        )


def test_all_patch_signatures_distinguish_absent_and_nullable_properties():
    schemas = DOCUMENT["components"]["schemas"]
    patch_ops = [item["patch"] for item in DOCUMENT["paths"].values() if "patch" in item]
    counts = Counter()
    for op in patch_ops:
        ref = op["requestBody"]["content"]["application/json"]["schema"]["$ref"]
        model_name = ref.rsplit("/", 1)[1]
        schema = schemas[model_name]
        parameters = inspect.signature(getattr(types, model_name.replace("-", ""))).parameters
        for field, definition in schema["properties"].items():
            parameter = parameters.get(field) or parameters[f"{field}_"]
            optional = field not in schema.get("required", [])
            nullable = any(branch.get("type") == "null" for branch in definition.get("anyOf", [definition]))
            alternatives = str(parameter.annotation).split(" | ")
            context = (op["operationId"], model_name, field)
            assert (parameter.default is OMIT) == optional, context
            assert ("Omit" in alternatives) == optional, context
            assert ("None" in alternatives) == nullable, context
            counts[optional, nullable] += 1
    assert len(patch_ops) == 38
    assert counts == {(True, True): 33, (True, False): 110, (False, False): 5}


def test_omission_null_secret_repr_and_decimal_round_trip():
    omitted = types.AgentOverrideInput()
    explicit = types.AgentOverrideInput.from_dict({"instructions": None})
    assert "instructions" not in omitted.to_dict()
    assert explicit.to_dict()["instructions"] is None
    login = types.LoginInput(email="person@example.com", password="real-value")
    assert login.to_dict()["password"] == "real-value" and "real-value" not in repr(login)
    assert types.RunStatus("future_status").value == "future_status"
    assert (
        types.PriceTierOutput.from_dict({"price": "0.1234567", "start": 0, "end": 12}).to_dict()["price"] == "0.1234567"
    )


@pytest.mark.parametrize("name", ["CredentialCreate", "CredentialRotation"])
@pytest.mark.parametrize("one_of", [None, [{"required": ["secret_ref"]}]])
def test_credential_source_projection_rejects_changed_exclusivity(name, one_of):
    document = deepcopy(DOCUMENT)
    schema = document["components"]["schemas"][name]
    if one_of is None:
        del schema["oneOf"]
    else:
        schema["oneOf"] = one_of
    with pytest.raises(ValueError, match=f"Unsupported credential source schema: {name}"):
        prepare(document, OVERLAY["schema_merges"])


def test_explicit_merge_cannot_discard_directional_schema():
    with pytest.raises(ValueError, match="discard direction-specific validation"):
        prepare(DOCUMENT, {"PriceTier": {"input": "PriceTier-Input", "output": "PriceTier-Output"}})
